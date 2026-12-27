from main import Inventario
def test_estados_y_atencion():
    inv=Inventario(); inv.agregar("Radios","comunicaciones",8,10,True); inv.agregar("Uniformes","vestuario",40,30); inv.agregar("Herramientas","taller",0,5)
    assert [e.nombre for e in inv.necesitan_atencion()]==["Radios","Herramientas"]
    assert inv.cobertura()==33.3
def test_categoria_vacio_y_validacion():
    inv=Inventario(); assert inv.cobertura()==100.0
    inv.agregar("Mochilas","vestuario",25,20); assert len(inv.por_categoria("vestuario"))==1
    try: inv.agregar("X","taller",-1,0); assert False
    except ValueError: pass
if __name__=="__main__":
    test_estados_y_atencion(); test_categoria_vacio_y_validacion(); print("OK 2 pruebas")
