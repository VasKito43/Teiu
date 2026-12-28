import info.openrocket.core.startup.OpenRocketCore;
import info.openrocket.core.file.*;
import info.openrocket.core.document.*;
import info.openrocket.core.material.Material;
import info.openrocket.core.rocketcomponent.*;
import info.openrocket.core.simulation.*;
import java.io.*; import java.util.*;
/** Rev. 1.3 (24/12/2026): troca a coifa (casca com fibra + espiga colada) pela coifa inteira impressa em PETG-CF, sem fibra.
 *  Serve para o .ork da estrutura e para o do conjunto atualizado. Uso: java CoifaInteira entrada.ork saida.ork massa_g cg_mm nome_do_foguete [simular] */
public class CoifaInteira {
    public static void main(String[] a) throws Exception {
        OpenRocketCore.initialize();
        OpenRocketDocument doc = new GeneralRocketLoader(new File(a[0])).load(); Rocket r = doc.getRocket(); r.enableEvents();
        NoseCone n = null; List<RocketComponent> fora = new ArrayList<>();
        for (RocketComponent c : r) { if (c instanceof NoseCone) n = (NoseCone) c; if (c.getName().startsWith("Ponta macica") || c.getName().startsWith("Espiga rev. 1")) fora.add(c); }
        if (n == null || fora.size() != 2) throw new RuntimeException("pecas nao achadas: " + fora);
        for (RocketComponent c : fora) c.getParent().removeChild(c);
        n.setName("Coifa inteira impressa em PETG-CF (casca 2,0 mm + espiga, peca unica) + acabamento de epoxi");
        n.setMaterial(Material.newMaterial(Material.Type.BULK, "PETG-CF", 1270, true));
        n.setThickness(0.002);
        n.setMassOverridden(true); n.setOverrideMass(Double.parseDouble(a[2]) / 1000);
        n.setCGOverridden(true); n.setOverrideCGX(Double.parseDouble(a[3]) / 1000);
        r.setName(a[4]); r.update();
        if (a.length > 5) for (Simulation s : doc.getSimulations()) { s.simulate(); FlightData f = s.getSimulatedData(); List<Double> e = f.getBranch(0).get(FlightDataType.TYPE_POSITION_X), v = f.getBranch(0).get(FlightDataType.TYPE_STABILITY);
            System.out.printf(Locale.US, "SIM %s | apogeu %.0f m | vmax %.1f | trilho %.1f | pouso %.1f m/s | leste %.0f m%n", s.getName(), f.getMaxAltitude(), f.getMaxVelocity(), f.getLaunchRodVelocity(), f.getGroundHitVelocity(), e.get(e.size() - 1)); }
        info.openrocket.core.masscalc.RigidBody st = info.openrocket.core.masscalc.MassCalculator.calculateStructure(r.getSelectedConfiguration()), la = info.openrocket.core.masscalc.MassCalculator.calculateLaunch(r.getSelectedConfiguration());
        System.out.printf(Locale.US, "MASSA sem motor %.3f CG %.1f | lancamento %.3f CG %.1f%n", st.getMass(), st.getCM().x * 1000, la.getMass(), la.getCM().x * 1000);
        StorageOptions so = new StorageOptions(); so.setSaveSimulationData(true);
        new GeneralRocketSaver().save(new File(a[1]), doc, so); System.out.println("salvo " + a[1] + " coifa " + n.getMass() * 1000 + " g"); System.exit(0);
    }
}
