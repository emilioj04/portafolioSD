"""Ejecuta los cuatro algoritmos en una sola PC."""

import berkeley
import cristian
import lamport
import vectores


def main() -> None:
    print("=== Cristian ===")
    cristian.todo()
    print("=== Berkeley ===")
    berkeley.todo()
    print("=== Lamport ===")
    lamport.main()
    print("=== Vectores ===")
    vectores.main()
    print("=== FIN ===")


if __name__ == "__main__":
    main()
