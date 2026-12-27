"""Inventario de equipo no letal con revisiones y stock mínimo (datos ficticios)."""
from dataclasses import dataclass, field

@dataclass
class Equipo:
    nombre: str; categoria: str; cantidad: int; minimo: int; revision_pendiente: bool = False
    @property
    def estado(self):
        if self.cantidad == 0: return "agotado"
        if self.cantidad < self.minimo: return "bajo mínimo"
        return "ok"

@dataclass
class Inventario:
    equipos: list = field(default_factory=list)
    def agregar(self, nombre, categoria, cantidad, minimo, revision_pendiente=False):
        if cantidad < 0 or minimo < 0: raise ValueError("cantidad/minimo no pueden ser negativos")
        self.equipos.append(Equipo(nombre, categoria, cantidad, minimo, revision_pendiente))
    def por_categoria(self, categoria):
        return [e for e in self.equipos if e.categoria == categoria]
    def necesitan_atencion(self):
        """Bajo mínimo/agotado o con revisión pendiente: lo que hay que mirar hoy."""
        return [e for e in self.equipos if e.estado != "ok" or e.revision_pendiente]
    def cobertura(self):
        """% de artículos en estado ok; 100 si el inventario está vacío."""
        if not self.equipos: return 100.0
        return round(100 * sum(1 for e in self.equipos if e.estado == "ok") / len(self.equipos), 1)
    def resumen(self):
        for e in self.equipos:
            extra = ", revisión pendiente" if e.revision_pendiente else ""
            print(f"- {e.nombre} ({e.categoria}): {e.cantidad}/{e.minimo} mínimo, {e.estado}{extra}")
        print(f"Cobertura ok: {self.cobertura()}% | Necesitan atención: {len(self.necesitan_atencion())}")

if __name__ == "__main__":
    inv = Inventario()
    inv.agregar("Uniformes", "vestuario", 40, 30); inv.agregar("Radios", "comunicaciones", 8, 10, True)
    inv.agregar("Mochilas", "vestuario", 25, 20); inv.agregar("Herramientas", "taller", 0, 5)
    inv.resumen()
