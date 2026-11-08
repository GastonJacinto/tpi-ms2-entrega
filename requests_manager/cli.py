from .models import Estado, SolicitudNueva
from .service import Solicitudes


def main() -> None:
    app = Solicitudes()
    print("Gestión de solicitudes académicas")
    while True:
        print("\n1 Registrar  2 Cambiar estado  3 Asignar responsable")
        print("4 Buscar  5 Reporte  0 Salir")
        opcion = input("Opción: ").strip()
        try:
            if opcion == "1":
                nueva = SolicitudNueva(*(input(etiqueta).strip() for etiqueta in (
                    "Estudiante: ", "Email: ", "Área: ", "Tipo: ", "Prioridad: ", "Descripción: "
                )))
                print(f"Solicitud #{app.registrar(nueva)} registrada")
            elif opcion == "2":
                solicitud_id = int(input("ID: "))
                estado = Estado(input("Estado (Pendiente, En revisión, Resuelta): ").strip())
                app.cambiar_estado(solicitud_id, estado)
                print("Estado actualizado")
            elif opcion == "3":
                app.asignar_responsable(int(input("ID: ")), input("Responsable: ").strip())
                print("Responsable asignado")
            elif opcion == "4":
                for solicitud in app.buscar(texto=input("Texto (vacío para todas): ")):
                    print(f"#{solicitud.id} {solicitud.estado.value} | {solicitud.estudiante} | {solicitud.descripcion}")
            elif opcion == "5":
                for estado, total in app.reporte().items():
                    print(f"{estado}: {total}")
            elif opcion == "0":
                break
            else:
                print("Opción inválida")
        except (ValueError, TypeError) as error:
            print(f"No se pudo completar la operación: {error}")
    app.close()


if __name__ == "__main__":
    main()
