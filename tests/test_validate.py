"""Catalog contract and source-backed pricing regression tests (stdlib only)."""
import copy
import contextlib
import io
import json
import unittest

from scripts.validate import CATALOG, check_shape


def band(service='standard', lower=0, upper=None, pricing=None):
    return {'service_tier': service, 'input_tokens_min': lower,
            'input_tokens_max': upper,
            'pricing': pricing if pricing is not None else {'input': 2, 'output': 10}}


def document():
    return {'schema_version': 3, 'currency': 'USD', 'unit': 'usd_per_million_tokens',
            'updated_at': '2026-10-07T00:00:00Z',
            'models': [{'id': 'example', 'provider': 'openai',
                        'pricing': {'input': 2, 'output': 10},
                        'pricing_tiers': [band()], 'as_of': '2026-10-07'}]}


class ValidationTests(unittest.TestCase):
    def reject(self, doc, message=None):
        with contextlib.redirect_stderr(io.StringIO()) as stderr:
            with self.assertRaises(SystemExit) as exc:
                check_shape(doc)
        self.assertEqual(exc.exception.code, 1)
        if message:
            self.assertIn(message, stderr.getvalue())

    def test_flat_catalog_without_tiers(self):
        doc = document()
        del doc['models'][0]['pricing_tiers']
        check_shape(doc)

    def test_adjacent_inclusive_bands_and_independent_services(self):
        doc = document()
        doc['models'][0]['pricing_tiers'] = [band(upper=272000),
            band(lower=272001), band('batch', pricing={'input': 1, 'output': 5})]
        check_shape(doc)

    def test_overlapping_and_duplicate_bands(self):
        for ranges in [[band(upper=272000), band(lower=272000)],
                       [band(), band(lower=272001)], [band(), band('batch'), band('batch')],
                       [band(), band('batch', upper=100), band('batch', lower=50)]]:
            with self.subTest(ranges=ranges):
                doc = document()
                doc['models'][0]['pricing_tiers'] = ranges
                self.reject(doc, 'overlapping')

    def test_unsorted_bands(self):
        doc = document()
        doc['models'][0]['pricing_tiers'] = [band(lower=11), band(upper=10)]
        check_shape(doc)
        doc['models'][0]['pricing_tiers'][1]['input_tokens_max'] = 11
        self.reject(doc, 'overlapping')

    def test_reversed_band(self):
        doc = document()
        doc['models'][0]['pricing_tiers'].append(band('batch', 10, 9))
        self.reject(doc, 'reversed')

    def test_missing_standard_zero_band(self):
        for bands in [[band('batch')], [band(lower=1)], []]:
            doc = document()
            doc['models'][0]['pricing_tiers'] = bands
            self.reject(doc)

    def test_flat_tier_mismatch_including_cache_fields(self):
        for pricing in [{'input': 3, 'output': 10},
                        {'input': 2, 'output': 10, 'cache_read': .1}]:
            doc = document()
            doc['models'][0]['pricing'] = pricing
            self.reject(doc, 'flat pricing must equal')

    def test_default_and_30m_write_must_match(self):
        doc = document()
        for pricing in [doc['models'][0]['pricing'], doc['models'][0]['pricing_tiers'][0]['pricing']]:
            pricing.update(cache_write=2.5, cache_30m_write=3)
        self.reject(doc, 'default and 30m')

    def test_bad_prices_on_flat_and_tier(self):
        for field in ['input', 'output', 'cache_read', 'cache_write',
                      'cache_5m_write', 'cache_1h_write', 'cache_30m_write', 'cache_12h_write']:
            for bad in [-1, True, None, '2', float('nan'), float('inf'), -float('inf')]:
                for tier in [False, True]:
                    with self.subTest(field=field, bad=bad, tier=tier):
                        doc = document()
                        target = doc['models'][0]['pricing_tiers'][0]['pricing'] if tier else doc['models'][0]['pricing']
                        target[field] = bad
                        self.reject(doc)

    def test_tiers_require_complete_input_output_without_inheritance(self):
        for missing in ['input', 'output']:
            doc = document()
            extra = band('batch', pricing={'input': 1, 'output': 5})
            del extra['pricing'][missing]
            doc['models'][0]['pricing_tiers'].append(extra)
            self.reject(doc, 'missing '+missing)
        doc = document()
        doc['models'][0]['pricing']['cache_read'] = .1
        doc['models'][0]['pricing_tiers'][0]['pricing']['cache_read'] = .1
        doc['models'][0]['pricing_tiers'].append(band('batch'))
        check_shape(doc)
        self.assertNotIn('cache_read', doc['models'][0]['pricing_tiers'][1]['pricing'])

    def test_invalid_range_types_and_service(self):
        for field, bad_values in [('input_tokens_min', [True, .5, -1, None]),
                                  ('input_tokens_max', [False, 1.5, -1, '100']),
                                  ('service_tier', ['default', None, 1])]:
            for value in bad_values:
                doc = document()
                doc['models'][0]['pricing_tiers'][0][field] = value
                self.reject(doc)

    def test_alias_collision_with_later_id_in_either_order(self):
        doc = document()
        second = copy.deepcopy(doc['models'][0])
        second['id'] = 'later'
        doc['models'][0]['aliases'] = ['LATER']
        doc['models'].append(second)
        self.reject(doc, 'collides with id')
        doc['models'].reverse()
        self.reject(doc, 'collides with id')

    def test_alias_and_id_duplicates(self):
        doc = document()
        doc['models'].append(copy.deepcopy(doc['models'][0]))
        self.reject(doc, 'duplicate id')
        doc['models'][1]['id'] = 'second'
        for m in doc['models']:
            m['aliases'] = ['shared']
        self.reject(doc, 'claimed by')
        doc = document()
        doc['models'][0]['aliases'] = ['Same', 'same']
        self.reject(doc, 'duplicate alias')

    def test_schema_shape_and_dates(self):
        for field, value in [('aliases', 'abc'), ('aliases', None),
                             ('context_window', True), ('as_of', '2026-02-30'),
                             ('id', 'example\n'), ('pricing', {'input': 1}),
                             ('unexpected', 1)]:
            doc = document()
            doc['models'][0][field] = value
            self.reject(doc)
        for field, value in [('schema_version', 1), ('schema_version', True),
                             ('updated_at', '2026-10-07'), ('models', []),
                             ('models', None), ('unexpected', 1)]:
            doc = document()
            doc[field] = value
            self.reject(doc)
        self.reject([])


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(CATALOG.read_text())
        cls.models = {m['id']: m for m in cls.doc['models']}

    def select(self, mid, service, input_tokens):
        return next(t['pricing'] for t in self.models[mid]['pricing_tiers']
                    if t['service_tier'] == service
                    and input_tokens >= t['input_tokens_min']
                    and (t['input_tokens_max'] is None or input_tokens <= t['input_tokens_max']))

    def test_catalog_valid(self):
        check_shape(self.doc)

    def test_gpt_sol_standard_boundary_and_services(self):
        short = {'input': 2, 'output': 10, 'cache_read': .1, 'cache_write': 2.5, 'cache_30m_write': 2.5, 'cache_12h_write': 5.0}
        long = {'input': 4, 'output': 15, 'cache_read': .2, 'cache_write': 5, 'cache_30m_write': 5, 'cache_12h_write': 10.0}
        for count, expected in [(0, short), (272000, short), (272001, long), (1050000, long)]:
            self.assertEqual(self.select('gpt-6.1-sol', 'standard', count), expected)
        self.assertEqual(self.select('gpt-6.1-sol', 'batch', 272000),
                         {'input': 1, 'output': 5, 'cache_read': .05, 'cache_write': 1.25, 'cache_30m_write': 1.25, 'cache_12h_write': 2.5})
        self.assertEqual(self.select('gpt-6.1-sol', 'batch', 272001)['output'], 7.5)
        self.assertEqual(self.select('gpt-6.1-sol', 'fast', 272000)['input'], 4)
        self.assertEqual(self.select('gpt-6.1-sol', 'ultrafast', 272000),
                         {'input': 12, 'output': 60, 'cache_read': .6, 'cache_write': 15, 'cache_30m_write': 15, 'cache_12h_write': 30.0})
        self.assertEqual(self.select('gpt-6.1-sol', 'ultrafast', 272001),
                         {'input': 24, 'output': 90, 'cache_read': 1.2, 'cache_write': 30, 'cache_30m_write': 30, 'cache_12h_write': 60.0})

    def test_cyber_boundary_and_unpublished_rates(self):
        self.assertEqual(self.select('gpt-6-cyber', 'standard', 272000),
                         {'input': 20, 'output': 100, 'cache_read': 2,
                          'cache_write': 25, 'cache_30m_write': 25, 'cache_12h_write': 50})
        self.assertEqual(self.select('gpt-6-cyber', 'standard', 272001),
                         {'input': 40, 'output': 150, 'cache_read': 4,
                          'cache_write': 50, 'cache_30m_write': 50, 'cache_12h_write': 100})
        with self.assertRaises(StopIteration):
            self.select('gpt-6-cyber', 'batch', 100)
        self.assertIn('Daybreak Red', self.models['gpt-6-cyber']['notes'])

    def test_november_13_aliases_and_service_prices(self):
        aliases = {a: m['id'] for m in self.doc['models'] for a in m.get('aliases', [])}
        self.assertEqual(aliases['fable[1m]'], 'claude-fable-5-2')
        self.assertEqual(aliases['fable-5.1'], 'claude-fable-5-1')
        self.assertEqual(aliases['gemini-4'], 'gemini-4-carbon')
        self.assertEqual(self.models['claude-fable-5-1']['status'], 'legacy')
        for family in ['fable', 'mythos']:
            mid = 'claude-' + family + '-5-2'
            self.assertEqual(self.models[mid]['context_window'], 1000000)
            self.assertEqual(self.select(mid, 'standard', 1000000),
                             {'input': 8, 'output': 40, 'cache_read': .2,
                              'cache_5m_write': 10, 'cache_1h_write': 16})
            self.assertEqual(self.select(mid, 'batch', 100)['cache_1h_write'], 8)
            self.assertEqual(self.select(mid, 'fast', 100)['cache_read'], .4)
        self.assertIn('verification', self.models['claude-mythos-5-2']['notes'])
        for mid, price, cached in [('gemini-4-carbon', 4, .2), ('gemini-4-hydrogen', 1.5, .075)]:
            self.assertEqual(self.models[mid]['context_window'], 1048576)
            for service, factor in [('standard', 1), ('batch', .5), ('flex', .5), ('priority', 1.8)]:
                self.assertEqual(self.select(mid, service, 1048576),
                                 {'input': round(price*factor, 8), 'output': round(price*5*factor, 8),
                                  'cache_read': round(cached*factor, 8)})
        self.assertNotIn('discounted', self.models['gemini-4-carbon']['notes'])
        self.assertIn('2026-11-30', self.models['claude-opus-4-8']['notes'])
        with self.assertRaises(StopIteration):
            self.select('claude-opus-4-8', 'fast', 100)
        self.assertEqual(self.models['claude-opus-4-8']['status'], 'current')

    def test_missing_long_context_service_is_not_standard(self):
        self.assertEqual(self.select('gpt-5.5-pro', 'batch', 272000)['input'], 15)
        with self.assertRaises(StopIteration):
            self.select('gpt-5.5-pro', 'batch', 272001)

    def test_grok_boundary(self):
        self.assertEqual(self.select('grok-4.7', 'standard', 199999)['input'], 2)
        self.assertEqual(self.select('grok-4.7', 'standard', 200000),
                         {'input': 4, 'output': 12, 'cache_read': 1})

    def test_november_additions_and_redirects(self):
        aliases = {a: m['id'] for m in self.doc['models'] for a in m.get('aliases', [])}
        self.assertEqual(aliases['terra'], 'gpt-6.1-terra')
        self.assertEqual(aliases['gemini-3.5-flash'], 'gemini-3.6-flash')
        self.assertEqual(aliases['gemini-3.7-flash'], 'gemini-3.8-flash')
        terra = self.select('gpt-6.1-terra', 'standard', 272001)
        self.assertEqual(terra['cache_12h_write'], 5)
        self.assertEqual(terra['cache_read'], .1)
        self.assertEqual(self.models['kimi-k3.1-pro-highspeed']['pricing']['cache_1h_write'], 8)
        self.assertEqual(self.select('kimi-k3.1-pro', 'batch', 1048576)['cache_1h_write'], 2.4)
        self.assertEqual(self.models['glm-5.3-flashx-legal']['pricing']['cache_read'], .075)
        self.assertEqual(self.models['mistral-large-2512']['status'], 'legacy')
        self.assertEqual(self.select('gemini-3.5-flash-lite', 'batch', 100)['cache_read'], .015)

    def test_google_batch_cache_is_independent(self):
        self.assertEqual(self.select('gemini-3.1-pro-preview', 'batch', 200000),
                         {'input': 1, 'output': 6, 'cache_read': .2})
        self.assertEqual(self.select('gemini-3.1-pro-preview', 'standard', 200001)['output'], 18)
        self.assertEqual(self.select('gemini-3.5-flash-lite', 'flex', 100)['cache_read'], .02)

    def test_provider_coverage_and_verified_rates(self):
        self.assertEqual({m['provider'] for m in self.doc['models']},
                         {'openai', 'anthropic', 'google', 'xai', 'meta', 'moonshot',
                          'deepseek', 'qwen', 'zhipu', 'mistral', 'cohere'})
        expected = {'deepseek-v4.1-flash': (.3, 1.2, .006),
                    'claude-opus-5-5': (4, 20, .2),
                    'mistral-large-4': (.7, 2.1, .07),
                    'glm-5.3': (1.4, 4.4, .26)}
        for mid, rates in expected.items():
            actual = self.models[mid]['pricing']
            self.assertEqual(tuple(actual[k] for k in ['input', 'output', 'cache_read']), rates)
        self.assertEqual(self.models['qwen3.8-flash']['pricing']['cache_read'], .014)
        self.assertNotIn('cache_read', self.models['qwen4-max']['pricing'])
        self.assertNotIn('cache_read', self.models['command-a-03-2025']['pricing'])

    def test_redirects_and_generic_aliases(self):
        aliases = {a.lower(): m['id'] for m in self.doc['models'] for a in m.get('aliases', [])}
        expected = {'sol': 'gpt-6.2-sol', 'astra': 'gpt-6.3-astra', 'codex': 'gpt-6.2-sol',
                    'cyber': 'gpt-6.2-cyber', 'opus': 'claude-opus-5-6',
                    'sonnet': 'claude-sonnet-5-6', 'fable': 'claude-fable-5-2',
                    'deepseek-v4-flash-vision-exp': 'deepseek-v4.1-flash',
                    'grok-code-fast-1': 'grok-build-0.1', 'grok-4-fast': 'grok-4.3',
                    'llama-4-maverick': 'gemma-4-31b-it'}
        for alias, mid in expected.items():
            self.assertEqual(aliases[alias], mid)
            self.assertNotIn(alias, self.models)
        self.assertEqual(aliases['5.6-sol'], 'gpt-5.6-sol')

    def test_anthropic_api_ids_and_legacy_alias_compatibility(self):
        expected = {
            'claude-opus-5', 'claude-opus-4-8', 'claude-sonnet-5',
            'claude-sonnet-4-6', 'claude-haiku-4-5-20251001',
            'claude-fable-5', 'claude-fable-5-1', 'claude-fable-5-2', 'claude-mythos-5-2',
            'claude-opus-5-5', 'claude-sonnet-5-5', 'claude-haiku-5-5',
            'claude-opus-5-6', 'claude-sonnet-5-6',
        }
        self.assertEqual({m['id'] for m in self.doc['models']
                          if m['provider'] == 'anthropic'}, expected)
        names = {name.lower(): m['id'] for m in self.doc['models']
                 for name in [m['id']] + m.get('aliases', [])}
        legacy = {
            'claude-opus-4.8': 'claude-opus-4-8',
            'claude-sonnet-4.6': 'claude-sonnet-4-6',
            'claude-haiku-4.5': 'claude-haiku-4-5-20251001',
            'claude-haiku-4-5': 'claude-haiku-4-5-20251001',
            'claude-fable-5.1': 'claude-fable-5-1',
            'claude-opus-5.5': 'claude-opus-5-5',
            'claude-sonnet-5.5': 'claude-sonnet-5-5',
            'opus-5-5': 'claude-opus-5-5',
            'fable-5-1': 'claude-fable-5-1',
        }
        for alias, mid in legacy.items():
            with self.subTest(alias=alias):
                self.assertEqual(names[alias], mid)
        self.assertEqual(names['gpt-6.1-sol'], 'gpt-6.1-sol')

    def test_first_party_kimi_refresh(self):
        self.assertEqual(self.models['kimi-k3']['pricing'],
                         {'input': 3, 'output': 15, 'cache_read': .3,
                          'cache_5m_write': 3, 'cache_1h_write': 6})
        self.assertEqual(self.models['kimi-k3']['context_window'], 1048576)
        self.assertEqual(self.models['kimi-k2.7-code']['pricing'],
                         {'input': .95, 'output': 4, 'cache_read': .19})
        self.assertEqual(self.models['kimi-k2.7-code']['context_window'], 262144)

    def test_qwen_global_scope_has_no_batch(self):
        self.assertEqual(self.select('qwen3.7-flash', 'standard', 256001)['output'], .66)
        with self.assertRaises(StopIteration):
            self.select('qwen3.7-flash', 'batch', 100)

    def test_google_retired_names_follow_the_billed_model(self):
        names = {a: m['id'] for m in self.doc['models'] for a in m.get('aliases', [])}
        for alias, mid in [('gemini-4-argon', 'gemini-4-carbon'), ('argon', 'gemini-4-carbon'),
                           ('gemini-2.5-pro', 'gemini-3.8-flash'),
                           ('gemini-2.5-flash', 'gemini-3.5-flash-lite')]:
            self.assertEqual(names[alias], mid)
            self.assertNotIn(alias, self.models)

    def test_december_claude_5_6(self):
        for mid, price in [('claude-opus-5-6', 4), ('claude-sonnet-5-6', 2)]:
            self.assertEqual(self.models[mid]['context_window'], 1000000)
            for service, factor in [('standard', 1), ('batch', .5)]:
                self.assertEqual(self.select(mid, service, 1000000),
                                 {'input': price*factor, 'output': price*5*factor,
                                  'cache_read': price*.05*factor,
                                  'cache_5m_write': price*1.25*factor, 'cache_1h_write': price*2*factor})
        self.assertEqual(self.select('claude-opus-5-6', 'fast', 0)['output'], 40)
        self.assertIn('not on the Claude API', self.models['claude-opus-5-6']['notes'])
        with self.assertRaises(StopIteration):
            self.select('claude-sonnet-5-6', 'fast', 0)

    def test_december_openai_services(self):
        def rates(i, o, r, w):
            return {'input': i, 'output': o, 'cache_read': r, 'cache_write': w,
                    'cache_30m_write': w, 'cache_12h_write': w*2}
        for mid in ['gpt-6.3-astra', 'gpt-6.2-astra']:
            self.assertEqual(self.select(mid, 'standard', 272000), rates(8, 40, .4, 10))
            self.assertEqual(self.select(mid, 'standard', 272001), rates(16, 60, .8, 20))
            self.assertEqual(self.select(mid, 'batch', 272001), rates(8, 30, .4, 10))
            self.assertEqual(self.select(mid, 'fast', 272000), rates(16, 80, .8, 20))
        self.assertEqual(self.select('gpt-6.2-sol', 'standard', 272000), rates(2, 10, .1, 2.5))
        # Regular Ultrafast is 6x Standard; the 3x promotion stays in notes.
        self.assertEqual(self.select('gpt-6.2-astra', 'ultrafast', 272000), rates(48, 240, 2.4, 60))
        self.assertEqual(self.select('gpt-6.2-sol', 'ultrafast', 272001), rates(24, 90, 1.2, 30))
        for mid in ['gpt-6.2-astra', 'gpt-6.2-sol']:
            self.assertIn('2027-02-28', self.models[mid]['notes'])
        for mid, service in [('gpt-6.3-astra', 'ultrafast'), ('gpt-6.3-astra', 'flex'), ('gpt-6.2-sol', 'flex')]:
            with self.assertRaises(StopIteration):
                self.select(mid, service, 0)
        self.assertEqual(self.select('gpt-6.2-cyber', 'standard', 272001), rates(80, 300, 4, 100))
        self.assertEqual(self.select('gpt-5.6-sol', 'standard', 272000), rates(5, 30, .5, 6.25))

    def test_december_other_providers(self):
        for mid, price in [('gemini-4-neon', 3), ('gemini-helium', 1.5)]:
            for service, factor in [('standard', 1), ('batch', .5), ('flex', .5), ('priority', 1.8)]:
                self.assertEqual(self.select(mid, service, 1048576),
                                 {'input': round(price*factor, 8), 'output': round(price*5*factor, 8),
                                  'cache_read': round(price*.05*factor, 8)})
            self.assertIn('2027-01-12', self.models[mid]['notes'])
        self.assertEqual(self.select('grok-4.7', 'batch', 199999),
                         {'input': 1.6, 'output': 4.8, 'cache_read': .4})
        self.assertEqual(self.select('grok-4.5', 'batch', 200000),
                         {'input': 3.2, 'output': 9.6, 'cache_read': .48})
        for mid, pricing in {
            'kimi-k3.2-flash': {'input': .3, 'output': 1.2, 'cache_read': .006,
                                'cache_5m_write': .3, 'cache_1h_write': .6},
            'glm-5.4': {'input': 1.4, 'output': 4.4, 'cache_read': .26},
            'mistral-5-flash': {'input': .21, 'output': .6, 'cache_read': .025},
            'mistral-5-nano': {'input': .105, 'output': .3, 'cache_read': .0125},
            'qwen4-max': {'input': 1.413, 'output': 4.24},
            'muse-glimmer-1.5-30b': {'input': .3, 'output': 1.2, 'cache_read': .04},
            'qwen4-35b-a3b': {'input': .057, 'output': .339, 'cache_read': .003},
        }.items():
            self.assertEqual(self.models[mid]['pricing'], pricing)
        for mid in ['grok-build-0.1', 'gpt-5.3-codex', 'gpt-5.4-nano', 'codestral-2508', 'kimi-k2.5']:
            self.assertEqual(self.models[mid]['status'], 'legacy')

    def test_kimi_endpoint_cache_and_batch_differences(self):
        # Kimi pricing/chat.md and pricing/batch: HighSpeed is its own endpoint.
        model = self.models['kimi-k2.6']
        self.assertEqual(model['pricing'], {'input': .95, 'output': 4, 'cache_read': .16})
        self.assertEqual(self.select(model['id'], 'batch', 262144),
                         {'input': .57, 'output': 2.4, 'cache_read': .1})
        highspeed = self.models['kimi-k2.7-code-highspeed']
        self.assertEqual(highspeed['pricing'], {'input': 1.9, 'output': 8, 'cache_read': .38})
        self.assertEqual(model['context_window'], 262144)
        self.assertEqual(highspeed['context_window'], 262144)
        self.assertNotIn('pricing_tiers', highspeed)
        names = {a: m['id'] for m in self.doc['models'] for a in m.get('aliases', [])}
        self.assertEqual(names['k2.6'], model['id'])
        self.assertEqual(names['k2.7-code-highspeed'], highspeed['id'])

    def test_haiku_boundary_and_sonnet_cache_refresh(self):
        self.assertEqual(self.select('claude-haiku-5-5', 'standard', 100000),
                         {'input': .1, 'output': .5, 'cache_read': .01,
                          'cache_5m_write': .125, 'cache_1h_write': .2})
        self.assertEqual(self.select('claude-haiku-5-5', 'standard', 100001),
                         {'input': .5, 'output': 2.5, 'cache_read': .05,
                          'cache_5m_write': .625, 'cache_1h_write': 1})
        self.assertEqual(self.select('claude-haiku-5-5', 'batch', 100001)['output'], 1.25)
        self.assertEqual(self.select('claude-sonnet-5-5', 'standard', 0)['cache_read'], .1)
        self.assertEqual(self.select('claude-sonnet-5-5', 'batch', 0)['cache_read'], .05)
        aliases = {a: m['id'] for m in self.doc['models'] for a in m.get('aliases', [])}
        self.assertEqual(aliases['haiku'], 'claude-haiku-5-5')
        self.assertEqual(aliases['haiku-4.5'], 'claude-haiku-4-5-20251001')

    def test_failed_verification_keeps_dates_and_notes(self):
        for mid in ['kimi-k2.5',
                    'chat-latest-07012026', 'gemini-3-pro-preview']:
            self.assertEqual(self.models[mid]['as_of'], '2026-09-01')
            self.assertIn('2026-10-07', self.models[mid]['notes'])


if __name__ == '__main__':
    unittest.main()
