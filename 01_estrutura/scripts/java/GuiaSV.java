import info.openrocket.core.startup.OpenRocketCore;
import info.openrocket.core.file.GeneralRocketLoader;
import info.openrocket.core.document.*;
import info.openrocket.core.rocketcomponent.*;
import info.openrocket.core.rocketcomponent.position.*;
import info.openrocket.core.motor.*;
import info.openrocket.core.simulation.*;
import info.openrocket.core.masscalc.*;
import info.openrocket.core.aerodynamics.*;
import info.openrocket.core.logging.WarningSet;
import java.io.*; import java.util.*;
public class GuiaSV {
  static ThrustCurveMotor eng(String p) throws Exception { try (InputStream in = new FileInputStream(p)) { return new info.openrocket.core.file.motor.GeneralMotorLoader().load(in, new File(p).getName()).get(0).build(); } }
  public static void main(String[] a) throws Exception {
    OpenRocketCore.initialize();
    // caso: nome, fator de arrasto (0 = sem botao, 1 = redondo do OR, 0.5 = gota)
    double[] fat = {0, 1.0, 0.5, 0.35};
    double[][] cdCache = new double[1][];
    for (double f : fat) {
      OpenRocketDocument doc = new GeneralRocketLoader(new File(a[0])).load();
      Rocket r = doc.getRocket(); r.enableEvents();
      ThrustCurveMotor mN = eng(a[1]), m9 = eng(a[2]);
      BodyTube sup = null, inf = null;
      for (RocketComponent c : r) { if (c instanceof BodyTube) { if (c.getName().startsWith("Tubo superior")) sup = (BodyTube) c; if (c.getName().startsWith("Tubo inferior")) inf = (BodyTube) c; }
        if (c instanceof MotorMount && ((MotorMount) c).isMotorMount()) for (FlightConfigurationId id : r.getIds()) { String n = r.getFlightConfiguration(id).getName(); MotorConfiguration mc = new MotorConfiguration((MotorMount) c, id); mc.setMotor(n.contains("90") || n.contains("fraco") ? m9 : mN); mc.setEjectionDelay(Motor.PLUGGED_DELAY); ((MotorMount) c).setMotorConfig(mc, id); } }
      RailButton[] b = new RailButton[2]; BodyTube[] par = {sup, inf}; double[] off = {0.415, 0.412};
      if (f > 0) for (int i = 0; i < 2; i++) { b[i] = new RailButton(0.016, 0.0076, 0.0132, 0.0037, 0.0047); b[i].setInstanceCount(1); par[i].addChild(b[i]); b[i].setAxialMethod(AxialMethod.TOP); b[i].setAxialOffset(off[i]); b[i].setAngleMethod(AngleMethod.RELATIVE); b[i].setAngleOffset(Math.PI / 4); b[i].setMassOverridden(true); b[i].setOverrideMass(0); }
      r.update();
      FlightConfiguration fc = r.getFlightConfiguration(r.getIds().get(0)); BarrowmanCalculator calc = new BarrowmanCalculator();
      if (f > 0) for (double M : new double[]{0.15, 0.3, 0.47}) { FlightConditions fcnd = new FlightConditions(fc); fcnd.setMach(M); fcnd.setAOA(0);
        Map<RocketComponent, AerodynamicForces> fa = calc.getForceAnalysis(fc, fcnd, new WarningSet());
        System.out.printf(Locale.US, "  f=%.2f M=%.2f CD total %.4f | botao frente %.4f tras %.4f%n", f, M, fa.get(r).getCD(), fa.get(b[0]).getCD(), fa.get(b[1]).getCD());
        if (f == 1.0 && M == 0.3) cdCache[0] = new double[]{fa.get(b[0]).getCD(), fa.get(b[1]).getCD()}; }
      if (f > 0 && f != 1.0) for (int i = 0; i < 2; i++) { b[i].setCDOverridden(true); b[i].setOverrideCD(f * cdCache[0][i]); }
      for (Simulation s : doc.getSimulations()) { if (!s.getName().contains("trilho 4 m")) continue; s.getOptions().setTimeStep(0.01); s.getOptions().getAverageWindModel().setAverage(0); s.getOptions().getAverageWindModel().setStandardDeviation(0); s.simulate(); FlightData d = s.getSimulatedData();
        System.out.printf(Locale.US, "f=%.2f %-60s apogeu %.1f vmax %.1f trilho %.2f%n", f, s.getName(), d.getMaxAltitude(), d.getMaxVelocity(), d.getLaunchRodVelocity()); }
    }
    System.exit(0);
  }
}
