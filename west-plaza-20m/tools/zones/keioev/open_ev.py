"""게이오 승강기 복도(z_keioev)를 잇기 위해 동서 통로 남쪽 벽의 1m를 튼다. 벽은 z_keiomall에 들어 있다. 다시 굽지 않는다. 두 번 돌려도 된다.
쓰는 법: python3 open_ev.py <data 폴더> <저장할 폴더>"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from cutbox import run
run(*sys.argv[1:3],'z_keiomall',(-150.2,42.01),(.98,-.04),[(.0,.981,-.10,.10,.604,2.90)])
