from vpython import *
import math

# 3D 스크린 배경 설정
scene = canvas(title="알고의 3D 태양계 융합실험 (직관적 궤도)", width=800, height=600, background=color.black)

# 카메라 시점 위에서 아래로 수직 고정
scene.up = vec(0, 0, -1)
scene.forward = vec(0, -1, 0)
scene.range = 15

# 천체 생성
sun = sphere(pos=vec(0,0,0), radius=1.5, color=color.yellow, emissive=True)
earth = sphere(pos=vec(10,0,0), radius=0.5, color=color.blue, make_trail=True)

# [수정] moon의 자체 make_trail은 끄고, 흰색 구체로 생성합니다.
moon = sphere(pos=vec(10.8,0,0), radius=0.15, color=color.white)

# [추가] 지구를 중심으로 달이 도는 '진짜 원형 궤도선' 생성
r_moon = 0.8
moon_orbit_line = ring(pos=earth.pos, axis=vec(0,1,0), radius=r_moon, thickness=0.02, color=color.gray(0.5))

# 물리 상수 설정
G = 1          
M_sun = 1000    

# 지구의 초기 속도 설정
r_earth = 10    
v_earth_orbit = math.sqrt(G * M_sun / r_earth)
earth.velocity = vec(0, 0, v_earth_orbit)

# 달의 공전 속도 설정
omega_moon = 8.0    
theta_moon = 0      

dt = 0.01

while True:
    rate(100)
   
    # 1. 지구 물리량 계산 및 위치 이동
    r_vec = earth.pos - sun.pos
    r_mag = r_vec.mag
    r_hat = r_vec.hat
   
    F_grav = - (G * M_sun * 1) / (r_mag**2) * r_hat
   
    earth.velocity += F_grav * dt
    earth.pos += earth.velocity * dt
   
    # ----------------------------------------------------
    # 2. 달의 위치 및 '지구 중심 궤도선' 업데이트
    # ----------------------------------------------------
    theta_moon += omega_moon * dt
   
    # 달의 위치 계산
    moon_x = earth.pos.x + r_moon * math.cos(theta_moon)
    moon_z = earth.pos.z + r_moon * math.sin(theta_moon)
    moon.pos = vec(moon_x, earth.pos.y, moon_z)
   
    # [핵심] 달의 공전 궤도선 중심을 항상 현재 지구 위치로 계속 옮겨줍니다.
    moon_orbit_line.pos = earth.pos
