import info.openrocket.core.startup.OpenRocketCore;
import info.openrocket.core.file.*;
import info.openrocket.core.file.motor.GeneralMotorLoader;
import info.openrocket.core.document.*;
import info.openrocket.core.material.Material;
import info.openrocket.core.rocketcomponent.*;
import info.openrocket.core.rocketcomponent.position.*;
import info.openrocket.core.motor.*;
import info.openrocket.core.simulation.*;
import info.openrocket.core.masscalc.*;
import info.openrocket.core.aerodynamics.*;
import info.openrocket.core.logging.WarningSet;
import info.openrocket.core.models.wind.*;
import info.openrocket.core.util.Coordinate;
import java.io.*;
import java.util.*;

/** Junta as versoes atuais do Teiu num .ork: estrutura rev. 1.2 + recuperacao rev. 3 + botoes de latao, com ajustes para o voo real.
 *  Uso: java Build entrada.ork saida.ork motor.eng motor90.eng [opcoes: sem_margem liso sem_botao isa vento0] */
public class Build {
    static Rocket rocket; static Set<String> op = new HashSet<>();
    static ThrustCurveMotor eng(String p) throws Exception { try (InputStream in = new FileInputStream(p)) { return new GeneralMotorLoader().load(in, new File(p).getName()).get(0).build(); } }
    static RocketComponent acha(String pre) { RocketComponent r = null; for (RocketComponent c : rocket) if (c.getName().startsWith(pre)) { if (r != null) throw new RuntimeException("dois: " + pre); r = c; } if (r == null) throw new RuntimeException("falta: " + pre); return r; }
    static void massa(String pre, double g, String novo) { MassComponent m = (MassComponent) acha(pre); m.setComponentMass(g/1000); if (novo != null) m.setName(novo); }
    static void botao(RocketComponent tubo, String nome, double x, double g) {
        RailButton b = new RailButton(0.014, 0.0079, 0.01315, 0.005, 0.00385);
        b.setName(nome); b.setMaterial(Material.newMaterial(Material.Type.BULK, "Latão", 8500, true)); b.setFinish(ExternalComponent.Finish.NORMAL);
        b.setInstanceCount(1); b.setAngleOffset(Math.PI/4);
        tubo.addChild(b); b.setAxialMethod(AxialMethod.TOP); b.setAxialOffset(x);
        b.setMassOverridden(true); b.setOverrideMass(g/1000);
    }
    static void margem(RocketComponent tubo, String nome, double g, double L) {
        MassComponent m = new MassComponent(); m.setName(nome); m.setComponentMass(g/1000); m.setLength(L); m.setRadius(0.028);
        tubo.addChild(m); m.setAxialMethod(AxialMethod.TOP); m.setAxialOffset(0);
    }
    static void vento(SimulationOptions o, double v10) {      // perfil de potencia, expoente 0,2, a partir de 10 m; vento de leste
        MultiLevelPinkNoiseWindModel w = o.getMultiLevelWindModel(); w.clearLevels();
        w.setAltitudeReference(WindModel.AltitudeReference.AGL);
        for (double h : new double[]{0, 10, 50, 100, 250, 500, 1000, 1500}) { double v = v10*Math.pow(Math.max(h, 10)/10, 0.2); w.addWindLevel(h, Math.round(v*10)/10.0, Math.PI/2, Math.round(v)/10.0); }
        o.setWindModelType(WindModelType.MULTI_LEVEL);
    }
    static Simulation sim(OpenRocketDocument doc, String nome, FlightConfigurationId id, double v10) {
        Simulation s = new Simulation(doc, rocket); s.setName(nome); s.setFlightConfigurationId(id);
        SimulationOptions o = s.getOptions();
        o.setLaunchLatitude(-24.05); o.setLaunchLongitude(-52.38); o.setLaunchAltitude(585);
        if (op.contains("isa")) { o.setLaunchAltitude(0); o.setISAAtmosphere(true); } else { o.setISAAtmosphere(false); o.setLaunchTemperature(273.15 + 27); o.setLaunchPressure(94500); }
        o.setLaunchRodLength(4.0); o.setLaunchIntoWind(false); o.setLaunchRodAngle(Math.toRadians(5)); o.setLaunchRodDirection(Math.PI/2);
        o.setTimeStep(0.01); vento(o, op.contains("vento0") ? 0.01 : v10);
        doc.addSimulation(s); return s;
    }
    public static void main(String[] a) throws Exception {
        for (int i = 4; i < a.length; i++) op.add(a[i]);
        OpenRocketCore.initialize();
        OpenRocketDocument doc = new GeneralRocketLoader(new File(a[0])).load(); rocket = doc.getRocket(); rocket.enableEvents();
        // recuperacao rev. 3 (mola comprada) e sem drogue (decisao de 21/12)
        massa("Mola de compressao", 97.16, "Mola de compressao o62 x 150 (arame 3,5, 7 espiras), rec. rev. 3");
        massa("Assento da mola", 13.78, "Assento da mola PETG + 3 parafusos 3,5 x 10, rec. rev. 3");
        RocketComponent dr = acha("Drogue"); dr.getParent().removeChild(dr);
        RocketComponent sup = acha("Tubo superior"), inf = acha("Tubo inferior");
        // botoes de trilho de latao (detalhe D5), x 665 e x 1122
        RocketComponent bv = acha("2 botoes de trilho 1010"); bv.getParent().removeChild(bv);
        massa("4 parafusos M4x6", 7.9, "3 parafusos M4x6 ISO 7380 + 4 insertos M4 (tubo superior)");
        if (!op.contains("sem_botao")) { botao(sup, "Botão de trilho da frente (latão, D5) + M4x20", 0.415, 15.1); botao(inf, "Botão de trilho de trás (latão, D5) + M4x20 + porca", 0.412, 15.9); }
        // construcao a mao: resina a mais (50% -> 55%), massa e tinta (~120 g/m2), cola, fios
        if (!op.contains("sem_margem")) { margem(sup, "ESTIMATIVA: resina, massa, tinta e cola da frente (trocar pelo peso real)", 45, 0.44); margem(inf, "ESTIMATIVA: resina, massa, tinta e cola de trás (trocar pelo peso real)", 55, 0.418); }
        if (!op.contains("liso")) for (RocketComponent c : rocket) if (c instanceof ExternalComponent) ((ExternalComponent) c).setFinish(ExternalComponent.Finish.NORMAL);
        rocket.setName("Teiú - conjunto atualizado em 24/12/2026"); rocket.setRevision("24/12/2026");
        rocket.setComment("Estrutura rev. 1.2 (compensado naval, aletas de G10, discos de alumínio) + recuperação rev. 3 (mola ø62 x 150, um paraquedas, sem drogue) + botões de trilho de latão em x 665 e x 1122 (detalhe D5) + motor I420-E rev. 9.\n"
            + "Ajustes para o voo real: acabamento de pintura comum, +100 g de construção à mão, curva do motor com partida e apagamento, Campo Mourão (585 m, 27 °C, 945 hPa), vento que aumenta com a altura.\n"
            + "Estimados, ainda sem medir: carga útil 500 g, eletrônica 150 g + comando do servo 30 g, os 100 g de construção, Cd do paraquedas (0,75) e o empuxo do motor. Trocar pelos valores pesados e medidos.");
        // configuracoes de voo
        FlightConfigurationId pr = null, co = null, ba = null; List<FlightConfigurationId> fora = new ArrayList<>();
        for (FlightConfigurationId id : rocket.getIds()) { String n = rocket.getFlightConfiguration(id).getName(); boolean f = n.contains("fraco"), A = n.startsWith("A"); if (A && !f) pr = id; else if (A) co = id; else if (!f) ba = id; else fora.add(id); }
        while (!doc.getSimulations().isEmpty()) doc.removeSimulation(0);
        for (FlightConfigurationId id : fora) doc.removeFlightConfigurationAndSimulations(id);
        rocket.getFlightConfiguration(pr).setName("Provável"); rocket.getFlightConfiguration(co).setName("Conservador (motor 10% mais fraco)"); rocket.getFlightConfiguration(ba).setName("Balístico (paraquedas não abre)");
        ThrustCurveMotor m = eng(a[2]), m90 = eng(a[3]);
        for (RocketComponent c : rocket) if (c instanceof MotorMount && ((MotorMount) c).isMotorMount()) for (FlightConfigurationId id : new FlightConfigurationId[]{pr, co, ba}) {
            MotorConfiguration mc = new MotorConfiguration((MotorMount) c, id); mc.setMotor(id == co ? m90 : m); mc.setEjectionDelay(Motor.PLUGGED_DELAY); ((MotorMount) c).setMotorConfig(mc, id); }
        Parachute p = (Parachute) acha("Principal");
        for (FlightConfigurationId id : new FlightConfigurationId[]{pr, co, ba}) { DeploymentConfiguration d = new DeploymentConfiguration(); d.setDeployEvent(id == ba ? DeploymentConfiguration.DeployEvent.NEVER : DeploymentConfiguration.DeployEvent.APOGEE); d.setDeployDelay(1.0); p.getDeploymentConfigurations().set(id, d); }
        rocket.setSelectedConfiguration(pr); rocket.update();
        sim(doc, "1. Provável: motor nominal, vento 2,5 m/s", pr, 2.5); sim(doc, "2. Conservador: motor 10% mais fraco, vento 6 m/s", co, 6.0); sim(doc, "3. Balístico: paraquedas não abre", ba, 2.5);
        boolean det = op.contains("detalhe");
        if (det) for (RocketComponent c : rocket) { Coordinate[] q = c.getComponentLocations(); System.out.printf(Locale.US, "COMP %-80s %7.1f g x %7.1f L %6.1f%n", c.getName(), c.getMass()*1000, q[0].x*1000, c.getLength()*1000); }
        for (FlightConfigurationId id : new FlightConfigurationId[]{pr}) { FlightConfiguration fc = rocket.getFlightConfiguration(id);
            RigidBody st = MassCalculator.calculateStructure(fc), la = MassCalculator.calculateLaunch(fc), bo = MassCalculator.calculateBurnout(fc); FlightConditions k = new FlightConditions(fc); k.setMach(0.3); k.setAOA(0);
            Coordinate cp = new BarrowmanCalculator().getCP(fc, k, new WarningSet()); double dr2 = fc.getReferenceLength();
            System.out.printf(Locale.US, "%s: sem motor %.3f kg CG %.1f | lanc %.3f CG %.1f | queima %.3f CG %.1f | CP %.1f | %.2f / %.2f cal | I long s/ motor %.4f rot %.5f%n", fc.getName(), st.getMass(), st.getCM().x*1000, la.getMass(), la.getCM().x*1000, bo.getMass(), bo.getCM().x*1000, cp.x*1000, (cp.x - la.getCM().x)/dr2, (cp.x - bo.getCM().x)/dr2, st.getLongitudinalInertia(), st.getRotationalInertia()); }
        for (Simulation s : doc.getSimulations()) { s.simulate(); FlightData fd = s.getSimulatedData(); FlightDataBranch b = fd.getBranch(0); int n = b.getLength() - 1;
            List<Double> t = b.get(FlightDataType.TYPE_TIME), E = b.get(FlightDataType.TYPE_POSITION_X), S = b.get(FlightDataType.TYPE_STABILITY), cd = b.get(FlightDataType.TYPE_DRAG_COEFF), M = b.get(FlightDataType.TYPE_MACH_NUMBER); double lo = 99, hi = -99; 
            for (int i = 0; i <= n; i++) { double v = S.get(i); if (t.get(i) > 0.35 && t.get(i) < fd.getTimeToApogee() - 4 && !Double.isNaN(v)) { lo = Math.min(lo, v); hi = Math.max(hi, v); } }
            System.out.printf(Locale.US, "SIM %-52s apogeu %6.1f  vmax %5.1f  Mach %.2f  amax %5.1f  t %5.2f  trilho %4.1f  abertura %4.1f  pouso %5.1f m/s  voo %5.0f s  leste %6.0f m  estab %.2f a %.2f%n", s.getName(), fd.getMaxAltitude(), fd.getMaxVelocity(), fd.getMaxMachNumber(), fd.getMaxAcceleration(), fd.getTimeToApogee(), fd.getLaunchRodVelocity(), fd.getDeploymentVelocity(), fd.getGroundHitVelocity(), fd.getFlightTime(), E.get(n), lo, hi);
            for (info.openrocket.core.logging.Warning w : fd.getWarningSet()) System.out.println("     aviso: " + w);
            if (det && s == doc.getSimulation(0)) for (double x = 0.04; x < 0.5; x += 0.04) for (int i = 0; i < n; i++) if (t.get(i) > 1.7 && M.get(i) < x) { System.out.printf(Locale.US, "CD (%.2f, %.3f)%n", M.get(i), cd.get(i)); break; } }
        if (!a[1].equals("-")) { StorageOptions so = new StorageOptions(); so.setSaveSimulationData(true); new GeneralRocketSaver().save(new File(a[1]), doc, so); System.out.println("salvo " + a[1]); }
        System.exit(0);
    }
}
