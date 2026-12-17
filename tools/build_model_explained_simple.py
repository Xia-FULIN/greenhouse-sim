"""A short, non-specialist edition derived from the frozen detailed explanation."""
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/site/model-explained'

def main():
    source=OUT/'data/explanation.json'
    d=json.loads(source.read_text(encoding='utf-8'))
    names=d['revision']['latest_results']
    profile=d['results'][names['profile']]
    fine=d['results'][names['convergence']]
    score=profile['heldout_teams_once_after_selection']['change_from_V1_baseline']['temperature_c']
    passed=sum(t['all_checks_pass'] for t in fine['teams'])
    total=len(fine['teams'])
    evidence=dict(schema='model-explained-non-specialist-v1',
        source_build_at_utc=d['meta']['built_at_utc'],source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        built_at_utc=datetime.now(timezone.utc).isoformat(),
        model_ready=d['revision']['live_gate']['ready'],
        temperature=dict(metric='RMSE',unit='degree C',baseline=score['baseline_rmse'],candidate=score['candidate_rmse'],
            improvement=-score['absolute_change'],relative_improvement=-score['relative_change_fraction'],
            teams=profile['method']['heldout_teams'],windows_per_team=len(profile['method']['window_starts_utc']),
            minutes_per_window=profile['method']['window_duration_minutes'],record=names['profile'],
            boundary='internal conditional propagation; historical development exposure; not external validation'),
        numerical_check=dict(passed_teams=passed,total_teams=total,failed_teams=[t['team'] for t in fine['teams'] if not t['all_checks_pass']],
            record=names['convergence'],boundary='retrospective timestep consistency; not prediction accuracy'))
    assert evidence['model_ready'] is False
    html=(OUT/'assets/simple-template.html').read_text(encoding='utf-8')
    replacements={
        '{{BASELINE}}':f"{score['baseline_rmse']:.3f}",
        '{{CANDIDATE}}':f"{score['candidate_rmse']:.3f}",
        '{{IMPROVEMENT}}':f"{-score['absolute_change']:.3f}",
        '{{PERCENT}}':f"{-score['relative_change_fraction']*100:.1f}",
        '{{PASSED}}':str(passed),'{{TOTAL}}':str(total),'{{FAILED}}':str(total-passed),
        '{{BASELINE_WIDTH}}':f"{score['baseline_rmse']/2.1*100:.3f}",
        '{{CANDIDATE_WIDTH}}':f"{score['candidate_rmse']/2.1*100:.3f}",
        '{{TEAM_DOTS}}':''.join('<span class="team-dot '+('ok' if t['all_checks_pass'] else 'fail')+'" aria-label="'+t['team']+('：本次检查通过' if t['all_checks_pass'] else '：本次检查失败')+'">'+('✓' if t['all_checks_pass'] else '×')+'</span>' for t in fine['teams']),
        '{{EVIDENCE}}':json.dumps(evidence,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'),
        '{{REVIEW_DATE}}':d['revision']['review_date_cn']}
    for key,value in replacements.items():
        assert key in html,key
        html=html.replace(key,value)
    assert '{{' not in html
    (OUT/'simple.html').write_text(html,encoding='utf-8')
    (OUT/'data/simple-evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(file=str(OUT/'simple.html'),bytes=(OUT/'simple.html').stat().st_size,sections=3,model_ready=False)))

if __name__=='__main__':main()
