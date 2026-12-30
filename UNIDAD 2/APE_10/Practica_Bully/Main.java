import java.util.ArrayList;
import java.util.List;

public class Main {

    public static void main(String[] args) {

        
        System.out.println("-----ALGORITMO BULLY--------");
        

        List<Proceso> procesos = new ArrayList<>();

        for (int i = 1; i <= 5; i++) {
            procesos.add(new Proceso(i));
        }

        System.out.println("\nESTADO INICIAL DEL SISTEMA");

        for (Proceso proceso : procesos) {
            proceso.mostrarEstado();
        }

        Proceso coordinador = procesos.get(4);

        System.out.println("\nCoordinador inicial: P"
                + coordinador.getId());

        Bully bully = new Bully(procesos, coordinador);

        // Simulacion de la falla
        System.out.println("\n=== FALLA DEL COORDINADOR ===");

        coordinador.setActivo(false);

        System.out.println("P5 ha sufrido una falla.");

        coordinador.mostrarEstado();

        // P2 comprueba el estado del coordinador
        Proceso p2 = procesos.get(1);

        System.out.println("\n=== DETECCION DE FALLA ===");

        if (!p2.enviarMensaje(coordinador, "PING")) {

            System.out.println("P2 detecta la falla de P5.");

            bully.iniciarEleccion(p2);
        }

        // Estado final
        System.out.println("\nESTADO FINAL DEL SISTEMA");

        for (Proceso proceso : procesos) {
            proceso.mostrarEstado();
        }

        System.out.println("\nCoordinador actual: P"
                + bully.getCoordinador().getId());
    }
}
