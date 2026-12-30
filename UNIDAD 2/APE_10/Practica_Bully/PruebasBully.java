import java.util.ArrayList;
import java.util.List;

public class PruebasBully {

    public static void main(String[] args) {

        int[] escenarios = {5, 9, 17};

        System.out.println("================================");
        System.out.println("   PRUEBAS DEL ALGORITMO BULLY");
        System.out.println("================================");

        for (int cantidad : escenarios) {
            ejecutarPrueba(cantidad);
        }
    }

    private static void ejecutarPrueba(int cantidad) {

        System.out.println("\n================================");
        System.out.println("ESCENARIO: " + cantidad + " PROCESOS");
        System.out.println("================================");

        List<Proceso> procesos = new ArrayList<>();

        // Creacion de procesos
        for (int i = 1; i <= cantidad; i++) {
            procesos.add(new Proceso(i));
        }

        // Coordinador inicial
        Proceso coordinador = procesos.get(cantidad - 1);

        System.out.println("Coordinador inicial: P"
                + coordinador.getId());

        Bully bully = new Bully(procesos, coordinador);

        // Simulacion de falla
        coordinador.setActivo(false);

        System.out.println("P" + coordinador.getId()
                + " ha sufrido una falla.");

        // P2 inicia la eleccion
        Proceso iniciador = procesos.get(1);

        if (!iniciador.enviarMensaje(coordinador, "PING")) {

            System.out.println("P2 detecta la falla.");

            bully.iniciarEleccion(iniciador);
        }

        // Validacion del nuevo coordinador
        int esperado = cantidad - 1;
        int obtenido = bully.getCoordinador().getId();

        System.out.println("\nVALIDACION DEL ESCENARIO");
        System.out.println("Procesos totales: " + cantidad);
        System.out.println("Procesos activos: " + (cantidad - 1));
        System.out.println("Coordinador esperado: P" + esperado);
        System.out.println("Coordinador obtenido: P" + obtenido);

        System.out.println("Resultado: "
                + (esperado == obtenido
                && bully.getCoordinador().isActivo()
                ? "CORRECTO" : "INCORRECTO"));
    }
}
