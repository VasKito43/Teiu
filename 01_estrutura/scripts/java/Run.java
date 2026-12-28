import info.openrocket.core.startup.OpenRocketCore;
import info.openrocket.core.file.GeneralRocketLoader;
import info.openrocket.core.file.GeneralRocketSaver;
import info.openrocket.core.file.motor.GeneralMotorLoader;
import info.openrocket.core.document.*;
import info.openrocket.core.rocketcomponent.*;
import info.openrocket.core.motor.*;
import info.openrocket.core.simulation.*;
import info.openrocket.core.masscalc.*;
import info.openrocket.core.aerodynamics.*;
import info.openrocket.core.logging.WarningSet;
import info.openrocket.core.util.Coordinate;
import java.io.*;
import java.util.*;

public class Run {
    static ThrustCurveMotor loadEng(String path) throws Exception {
        GeneralMotorLoader l = new GeneralMotorLoader();
        try (InputStream in = new FileInputStream(path)) {
            return l.load(in, new File(path).getName()).get(0).build();
        }
    }
    public static void main(String[] a) throws Exception {
        String in = a[0], out = a[1], engNom = a[2], eng90 = a[3], csvDir = a.length > 4 ? a[4] : null;
        OpenRocketCore.initialize();
        OpenRocketDocument doc = new GeneralRocketLoader(new File(in)).load();
        Rocket rocket = doc.getRocket();
        rocket.enableEvents();
        ThrustCurveMotor mNom = loadEng(engNom), m90 = loadEng(eng90);
        for (RocketComponent c : rocket) {
            if (c instanceof MotorMount && ((MotorMount) c).isMotorMount()) {
                MotorMount mm = (MotorMount) c;
                for (FlightConfigurationId id : rocket.getIds()) {
                    String n = rocket.getFlightConfiguration(id).getName();
                    MotorConfiguration mc = new MotorConfiguration(mm, id);
                    mc.setMotor(n.contains("90") || n.contains("fraco") ? m90 : mNom);
                    mc.setEjectionDelay(Motor.PLUGGED_DELAY);
                    mm.setMotorConfig(mc, id);
                }
            }
        }
        rocket.update();
        double len = 0;
        for (RocketComponent c : rocket) {
            Coordinate[] p = c.getComponentLocations();
            if (c instanceof SymmetricComponent) len = Math.max(len, p[0].x + c.getLength());
            System.out.printf(Locale.US, "COMP %-62s m=%8.1f g  x=%7.1f  L=%6.1f  cg=%7.1f%n", c.getName(), c.getMass()*1000, p[0].x*1000, c.getLength()*1000, (p[0].x + c.getComponentCG().x)*1000);
        }
        System.out.printf(Locale.US, "COMPRIMENTO %.1f mm%n", len*1000);
        BarrowmanCalculator calc = new BarrowmanCalculator();
        for (FlightConfigurationId id : rocket.getIds()) {
            FlightConfiguration fc = rocket.getFlightConfiguration(id);
            RigidBody st = MassCalculator.calculateStructure(fc);
            RigidBody bo = MassCalculator.calculateBurnout(fc);
            RigidBody la = MassCalculator.calculateLaunch(fc);
            FlightConditions cond = new FlightConditions(fc);
            cond.setMach(0.3); cond.setAOA(0); cond.setTheta(0);
            Coordinate cp = calc.getCP(fc, cond, new WarningSet());
            double dref = fc.getReferenceLength();
            System.out.printf(Locale.US, "MASS %s: estrutura %.4f kg CG %.1f | lanc %.4f CG %.1f | burnout %.4f CG %.1f | CP %.1f (M0,3) | estab lanc %.2f cal burnout %.2f cal | dref %.1f%n",
                fc.getName(), st.getMass(), st.getCM().x*1000, la.getMass(), la.getCM().x*1000, bo.getMass(), bo.getCM().x*1000, cp.x*1000,
                (cp.x - la.getCM().x)/dref, (cp.x - bo.getCM().x)/dref, dref*1000);
        }
        List<Simulation> base = new ArrayList<>(doc.getSimulations());
        for (Simulation s : base) {
            s.getOptions().setTimeStep(0.01);
            s.simulate();
            FlightData fd = s.getSimulatedData();
            FlightDataBranch b = fd.getBranch(0);
            List<Double> t = b.get(FlightDataType.TYPE_TIME), stab = b.get(FlightDataType.TYPE_STABILITY), xy = b.get(FlightDataType.TYPE_POSITION_XY),
                acc = b.get(FlightDataType.TYPE_ACCELERATION_TOTAL), vt = b.get(FlightDataType.TYPE_VELOCITY_TOTAL), z = b.get(FlightDataType.TYPE_ALTITUDE),
                drag = b.get(FlightDataType.TYPE_DRAG_FORCE), mass = b.get(FlightDataType.TYPE_MASS), thr = b.get(FlightDataType.TYPE_THRUST_FORCE);
            double tApo = fd.getTimeToApogee(), smin = 99, s03 = Double.NaN;
            for (int i = 0; i < t.size(); i++) { if (t.get(i) < 0.3 || t.get(i) > tApo - 2) continue; double sv = stab.get(i); if (!Double.isNaN(sv) && sv < smin) smin = sv; }
            double maxDM = 0; for (int i = 0; i < t.size(); i++) { if (t.get(i) > tApo) break; if (thr.get(i) > 1.0) continue; maxDM = Math.max(maxDM, drag.get(i)/mass.get(i)); }
            System.out.printf(Locale.US, "SIM %s | apogeu %.0f m | vmax %.1f | amax %.1f m/s2 | t_apo %.2f | trilho %.1f m/s | abertura %.1f | pouso %.2f | voo %.0f s | deriva %.0f | estab min %.2f | D/M max %.2f%n",
                s.getName(), fd.getMaxAltitude(), fd.getMaxVelocity(), fd.getMaxAcceleration(), tApo, fd.getLaunchRodVelocity(), fd.getDeploymentVelocity(), fd.getGroundHitVelocity(), fd.getFlightTime(), xy.get(xy.size()-1), smin, maxDM);
            for (info.openrocket.core.logging.Warning w : fd.getWarningSet()) System.out.println("   aviso: " + w);
            if (csvDir != null) {
                String fn = csvDir + "/" + s.getName().split(":")[0].trim().replace(' ', '_') + ".csv";
                try (PrintWriter pw = new PrintWriter(new FileWriter(fn))) {
                    pw.println("t_s,altitude_m,v_m_s,a_m_s2,deriva_m,massa_kg,arrasto_N,empuxo_N,estabilidade_cal");
                    for (int i = 0; i < t.size(); i += 5) pw.printf(Locale.US, "%.3f,%.2f,%.2f,%.2f,%.1f,%.4f,%.2f,%.2f,%.3f%n", t.get(i), z.get(i), vt.get(i), acc.get(i), xy.get(i), mass.get(i), drag.get(i), thr.get(i), stab.get(i));
                }
            }
        }
        if (!out.equals("-")) {
            StorageOptions so = new StorageOptions();
            so.setSaveSimulationData(true);
            new GeneralRocketSaver().save(new File(out), doc, so);
            System.out.println("saved " + out);
        }
    }
}
