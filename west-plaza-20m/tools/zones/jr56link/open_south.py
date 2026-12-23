"""신남쪽 구역(z_southgate)의 먼 배경 땅(zu_far, 높이 3.45)이 5·6번선 북쪽 계단 구멍을 가로질러 검게 비치므로 그 자리만 뺀다. 다시 굽지 않는다. 두 번 돌려도 된다.
쓰는 법: python3 open_south.py <data 폴더> <저장할 폴더>. z_southgate를 다시 구웠으면 kabukist, z_shindori의 open_southgate.py 다음에 돌린다"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from cutbox import run
run(*sys.argv[1:3],'z_southgate',(36.02,-59.50),(.9964,.0849),[(-1.75,1.75,-.3,10.4,3.35,3.55)])      # 계단 위 끝에서 북쪽으로
