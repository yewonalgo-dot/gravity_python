from vpython import *

# [1] 3D 스크린 배경 설정 (제목과 해상도, 배경식 지정)
scene = canvas(title="예원이의 3D 태양계 융합실험", width=800, height=600, background=color.black)

# [2] 중심축이 될 태양 구체 생성 (위치, 반지름, 색상 설정)
sun = sphere(pos=vec(0,0,0), radius=1.5, color=color.yellow, emissive = True)

# [3] 지구 생성 및 이동 궤적(Trail) 옵션 활성화
earth = sphere(pos=vec(10,0,0), radius=0.5, color=color.blue, make_trail=True)

# [4] 뉴턴 만유인력 상치(G) 및 초기 속도 벡터 설정
G = 1 #만유인력 상수(Universal Gravitational Constant) 
M_sun = 1000  # 태양의 가상 질량
r = 10        # 태양과 지구 사이의 거리

# 원운동을 위한 이론적 유도 속도 공식(v = sqrt(G * M / r))
import math
v_orbit = math.sqrt(G * M_sun / r) 
earth.velocity = vec(0,0,v_orbit) # Z축 방향으로 던져 초기 원운동 유도

dt = 0.01 # 가상 시간의 변화량 (프레임 간격)

while True:
    rate(100) # 초당 100회 루프 실행(에니메이션 속도 제어)
    
    #[5] 지구에서 태양을 향하는 거리 벡터 및 크기 계산
    r_vec = earth.pos-sun.pos
    r_mag = r_vec.mag # 두 천체 사이의 직선 거리
    r_hat = r_vec.hat # 중력의 방향을 나타내는 단위 벡터

    #[6] 만유인력 수식 적용 (방향은 항상 당기는 인력이므로 마이너스)
    F_grav = -(G*M_sun*1)/(r_mag**2)*r_hat
    
    #[7] 뉴턴 제 2법칙 (F=ma -> a=F/m)을 이용한 속도 및 위치 갱신
    # 지구 질량이 1이므로 가속도는 힘(F_grav)과 같습니다.
    earth.velocity += F_grav * dt
    earth.pos += earth.velocity * dt







    
    