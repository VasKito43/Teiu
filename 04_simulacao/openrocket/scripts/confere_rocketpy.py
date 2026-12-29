# motor rev. 10 (cano 50 x 3 x 320) e espacador de 30 g; estrutura rev. 1.6 (coifa em 2 pecas); massa, CG e inercia do OpenRocket
# rev. 1.5: mass=2.525, inertia=(.2466,.2466,.0022), CG .5444 -> 985, 797 e 985 m
import warnings; warnings.filterwarnings('ignore')
import numpy as np
from rocketpy import Rocket,Environment,Flight,SolidMotor
cd=[(0,.411),(.08,.411),(.12,.413),(.16,.416),(.2,.419),(.24,.422),(.28,.426),(.32,.429),(.36,.434),(.4,.438),(.44,.444),(.5,.45)]
def mot(f):
    return SolidMotor(thrust_source=f,dry_mass=.650,dry_inertia=(.0091,.0091,.0003),center_of_dry_mass_position=.184,grains_center_of_mass_position=.2025,grain_number=4,grain_separation=.003,grain_density=1750,grain_outer_radius=.02085,grain_initial_inner_radius=.008,grain_initial_height=.0657,nozzle_radius=.01275,throat_radius=.005)
def voo(f,v10,chute=True):
    e=Environment(latitude=-24.05,longitude=-52.38,elevation=585)
    h=np.array([0,10,50,100,250,500,1000,1500]); v=v10*(np.maximum(h,10)/10)**.2; z=np.arange(500,3100,100.)
    T=300-.0065*(z-585); P=94500*(T/300)**5.25588
    e.set_atmospheric_model(type='custom_atmosphere',pressure=[(a,b) for a,b in zip(z,P)],temperature=[(a,b) for a,b in zip(z,T)],wind_u=[(585.+a,-b) for a,b in zip(h,v)]+[(4000.,-v[-1])],wind_v=0)
    r=Rocket(radius=.0385,mass=2.578,inertia=(.2545,.2545,.0023),power_off_drag=cd,power_on_drag=cd,center_of_mass_without_motor=.5367,coordinate_system_orientation='nose_to_tail')
    r.add_motor(mot(f),position=1.1786); r.set_rail_buttons(.665,1.122); r.add_nose(length=.25,kind='ogive',position=0)
    r.add_free_form_fins(n=4,shape_points=[(0,0),(.0653,.0901),(.1097,.0939),(.1089,0)],position=1.0041); r.add_tail(top_radius=.0385,bottom_radius=.0305,length=.05,position=1.128)
    if chute: r.add_parachute('p',cd_s=1.8375,trigger='apogee',lag=1.)
    f=Flight(rocket=r,environment=e,rail_length=4,inclination=85,heading=90)
    print(f'apogeu {f.apogee-585:.1f} vmax {f.max_speed:.1f} t {f.apogee_time:.2f} trilho botao frente {f.out_of_rail_velocity:.1f} leste {f.x_impact:.0f} v {f.impact_velocity:.1f} tf {f.t_final:.0f} estab {f.initial_stability_margin:.2f}')
voo('Teiu-I360EG10.eng',2.5); voo('Teiu-I360EG10-90pct.eng',6.); voo('Teiu-I360EG10.eng',2.5,False)
