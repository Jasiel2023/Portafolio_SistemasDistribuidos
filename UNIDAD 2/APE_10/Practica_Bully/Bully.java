import java.util.List;
import java.util.Set;
import java.util.HashSet;

public class Bully {

    private final List<Proceso> procesos;
    private Proceso coordinador;
    private final Set<Integer> participantes;

    public Bully(List<Proceso> procesos, Proceso coordinador) {
        this.procesos = procesos;
        this.coordinador = coordinador;
        this.participantes = new HashSet<>();
    }

    public Proceso getCoordinador() {
        return coordinador;
    }

    public void iniciarEleccion(Proceso iniciador) {

        participantes.clear();
        Proceso.reiniciarContador();

        System.out.println("\n=== INICIO DE ELECCION ===");

        long inicio = System.nanoTime();

        ejecutarEleccion(iniciador);

        long fin = System.nanoTime();

        double tiempoMs = (fin - inicio) / 1_000_000.0;

        System.out.println("\n=== RESULTADOS DE LA ELECCION ===");

        System.out.println("Nuevo coordinador: P"
                + coordinador.getId());

        System.out.println("Total de mensajes: "
                + Proceso.getTotalMensajes());

        System.out.printf("Tiempo de convergencia: %.3f ms%n",
                tiempoMs);
    }

    private void ejecutarEleccion(Proceso proceso) {

        if (!proceso.isActivo()
                || !participantes.add(proceso.getId())) {
            return;
        }

        System.out.println("\nP" + proceso.getId()
                + " inicia una eleccion.");

        boolean existeSuperiorActivo = false;

        for (Proceso superior : procesos) {

            if (superior.getId() > proceso.getId()) {

                boolean respuesta = proceso.enviarMensaje(
                        superior, "ELECTION");

                if (respuesta) {

                    superior.enviarMensaje(proceso, "OK");
                    existeSuperiorActivo = true;
                }
            }
        }

        if (!existeSuperiorActivo) {

            coordinador = proceso;

            System.out.println("\nP" + proceso.getId()
                    + " se declara nuevo coordinador.");

            for (Proceso destino : procesos) {

                if (destino.getId() != proceso.getId()
                        && destino.isActivo()) {

                    proceso.enviarMensaje(
                            destino, "COORDINATOR");
                }
            }

        } else {

            for (Proceso superior : procesos) {

                if (superior.getId() > proceso.getId()
                        && superior.isActivo()) {

                    ejecutarEleccion(superior);
                }
            }
        }
    }
}
