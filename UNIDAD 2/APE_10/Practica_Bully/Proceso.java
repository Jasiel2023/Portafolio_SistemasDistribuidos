public class Proceso {

    private final int id;
    private boolean activo;
    private static int totalMensajes = 0;

    public Proceso(int id) {
        this.id = id;
        this.activo = true;
    }

    public int getId() {
        return id;
    }

    public boolean isActivo() {
        return activo;
    }

    public void setActivo(boolean activo) {
        this.activo = activo;
    }

    public static int getTotalMensajes() {
        return totalMensajes;
    }

    public static void reiniciarContador() {
        totalMensajes = 0;
    }

    public boolean enviarMensaje(Proceso destino, String mensaje) {

        if (!activo) {
            return false;
        }

        totalMensajes++;

        System.out.println("P" + id + " -> P"
                + destino.getId() + ": " + mensaje);

        if (!destino.isActivo()) {
            System.out.println("   P" + destino.getId()
                    + " no responde.");
            return false;
        }

        return true;
    }

    public void mostrarEstado() {
        System.out.println("Proceso P" + id
                + " - Estado: "
                + (activo ? "Activo" : "Inactivo"));
    }
}
