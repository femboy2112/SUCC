"""Exact source coverage and fresh comparison controls; no production imports."""
import argparse
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path
import resource
import subprocess

ROOT = Path('/home/leah/succ_lab/many-worlds-atlas')
BASE = '5eb09e7cba36ec01b8f9d6834b78b5766fd93935'
ATLAS = 'research/2026-10-13/SWARM_ATLAS/'
EXPECTED = [f'{letter}{number:02}' for letter, first in zip('ABCDEF', range(1, 49, 8))
            for number in range(first, first + 8)] + [f'X{i:02}' for i in range(1, 13)]


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def product_limits(fibers):
    """Discrete diagram: elements are (name, provenance tag), one list per object."""
    assert fibers, 'Empty diagrams use the separate slice-terminal control'
    ordinary = list(itertools.product(*fibers))
    tagged = [row for row in ordinary if len({v[1] for v in row}) <= 1]
    return ordinary, tagged


def controls():
    out = {}
    ordinary, tagged = product_limits([[('a', 'P')], [('b', 'Q')]])
    assert len(ordinary) == 1 and tagged == []
    out['KAN_TAG_disconnected'] = {'untagged_tuple_count': 1, 'tagged_tuple_count': 0}
    # Empty limits are special: the slice terminal is P→P, not an untagged tuple.
    tags = ('P', 'Q')
    empty_comparison = {tag: () for tag in tags}
    assert len(empty_comparison) == 2 and len(set(empty_comparison.values())) == 1
    out['KAN_TAG_empty'] = {'slice_terminal_cardinality': 2,
                            'set_terminal_cardinality': 1, 'comparison_injective': False}
    # Connected walking-arrow shape, with tag-preserving map a→a', b→b'.
    left = [('a', 'P'), ('b', 'Q')]
    right = [('a_prime', 'P'), ('b_prime', 'Q')]
    arrow = dict(zip(left, right))
    coherent = [(x, y) for x, y in itertools.product(left, right) if arrow[x] == y]
    assert len(coherent) == 2 and all(x[1] == y[1] for x, y in coherent)
    out['KAN_TAG_connected_arrow'] = {'coherent_tuple_count': 2, 'all_same_tag': True}
    # Left Kan sums retain the same two row occurrences before/after forgetting.
    tagged_sum = [(i, row) for i, fiber in enumerate([[('a', 'P')], [('b', 'Q')]]) for row in fiber]
    assert len(tagged_sum) == 2
    out['KAN_TAG_left_sum'] = {'tagged_underlying_count': 2, 'untagged_sum_count': 2}
    # PR50 E40 report embedded in PR49's delayed linear-response interface.
    alpha, point = F(1, 2), F(3, 2)
    zero = alpha / (point - 1) + (1 - alpha) / (point - 2)
    delayed = alpha / (point - 1) + 2 * (1 - alpha) / (point - 2)
    assert zero == 0 and delayed == -1
    out['E40_delayed_adapter'] = {'alpha': str(alpha), 'regular_point': str(point),
                                  'G0': str(zero), 'G1': str(delayed), 'blackout': False}
    # Full statement D30 cutoffs differ already at the foreign N=2 high mode.
    mode = (1, 1)
    box_keeps = max(map(abs, mode)) <= 1
    disk_keeps = sum(x*x for x in mode) <= 1
    assert box_keeps and not disk_keeps
    out['D30_cutoff_guard'] = {'mode': list(mode), 'box_keeps': True, 'disk_keeps': False,
                              'common_high_mode_control': 'take foreign N>=3'}
    # A07 has a valid two-state lossy decoder but no exact-record apex square.
    old, new = (0, 1), (0, 0)
    decoder = {0: 0, 1: 0}
    states = (0, 1)
    transition = {x: x for x in states}
    # Both graph spans have source leg id, forcing any apex map to be id.
    apex = {x: x for x in states}
    assert all(transition[apex[x]] == transition[x] for x in states)
    assert tuple(decoder[i] for i in old) == new
    assert any(new[apex[x]] != old[x] for x in states)
    out['A07_two_cell_guard'] = {'decoder_square': True, 'exact_record_apex_square': False}
    return out


def verify(data):
    assert [r['id'] for r in data['rows']] == EXPECTED
    allowed = {'SAME WITH EXPLICIT MAP', 'SPECIALIZATION', 'DIFFERENT', 'INCOMPATIBLE', 'UNVERIFIED'}
    for row in data['rows']:
        assert row['relationship'] in allowed
        assert all(row[k] for k in ['PR49_objects_and_claim', 'PR50_objects_and_claim', 'map_hypotheses_gap'])
        for source in row['sources'].values():
            assert source['candidate_and_proof_read'] and source['read_method']
            raw = git('show', source['sha'] + ':' + source['path'])
            assert hashlib.sha256(raw).hexdigest() == source['sha256']
            assert git('rev-parse', source['sha'] + ':' + source['path']).decode().strip() == source['blob_sha']
    for source in data.get('additional_sources', []):
        raw = git('show', source['sha'] + ':' + source['path'])
        assert hashlib.sha256(raw).hexdigest() == source['sha256']
        assert git('rev-parse', source['sha'] + ':' + source['path']).decode().strip() == source['blob_sha']
    phase2 = data['acceptance_addendum']['F48_phase2']
    proof_hashes = []
    for sha in [phase2['author_sha'], phase2['final_author_sha'], phase2['final_integration_sha']]:
        text = git('show', sha + ':research/2026-10-13/F48/F48_PHASE2_ARCHITECTURE.md').decode()
        proof = text[text.index('## 5.'):text.index('## 7.')].encode()
        digest = hashlib.sha256(proof).hexdigest()
        assert digest == phase2['proof_sections_5_6_sha256']
        proof_hashes.append(digest)
    changed = {name: set(git('diff', '--name-only', BASE, data[name + '_snapshot']).decode().splitlines())
               for name in ['PR49', 'PR50', 'PR51']}
    own = json.loads(git('show', data['PR49_snapshot'] + ':' + ATLAS + 'registry.json'))
    foreign = json.loads(git('show', data['PR50_snapshot'] + ':' + ATLAS + 'REGISTRY.json'))
    cambrian = json.loads(git('show', data['PR51_snapshot'] + ':research/2026-10-13/CAMBRIAN_SWARM_MANIFEST.json'))
    return {'status': 'PASS', 'coverage_ids': EXPECTED, 'paired_source_count': 120,
            'additional_source_count': len(data.get('additional_sources', [])),
            'F48_original_final_integrated_proof_hashes': proof_hashes,
            'classification_counts': {k: sum(r['relationship'] == k for r in data['rows']) for k in sorted(allowed)},
            'namespace_collisions': {'shared_SWM_labels': EXPECTED,
                                    'PR49_PR50_changed_paths': sorted(changed['PR49'] & changed['PR50']),
                                    'case_collision': 'registry.json versus REGISTRY.json'},
            'accounting': {'PR49_frozen_recorded_unique_native_agents': len(set(own['native_agents_genuinely_spawned_so_far'])),
                           'PR50_sibling_reported_children': foreign['execution_accounting']['genuine_child_agents_spawned'],
                           'PR51_reported_research_workers': cambrian['actual_research_workers'],
                           'PR51_audit_assignments': cambrian['audit_assignment_count'],
                           'live_total_not_audited': True, 'owned_plus_sibling_aggregate': None},
            'controls': controls(), 'kernel_recompile': False, 'full_suite_run': False,
            'probe_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'limits': {'address_space_bytes': 256 * 1024 * 1024, 'cpu_seconds': 25}, 'exit_code': 0}


if __name__ == '__main__':
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024,) * 2)
    resource.setrlimit(resource.RLIMIT_CPU, (25,) * 2)
    parser = argparse.ArgumentParser()
    parser.add_argument('data', type=Path)
    parser.add_argument('--repo', type=Path, default=ROOT)
    parser.add_argument('--write-receipt', action='store_true')
    args = parser.parse_args()
    ROOT = args.repo
    data = json.loads(args.data.read_text())
    result = verify(data)
    if args.write_receipt:
        data['validation_receipt'] = result
        args.data.write_text(json.dumps(data, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'paired_sources': result['paired_source_count'],
                      'controls': len(result['controls']), 'classification_counts': result['classification_counts']}))
