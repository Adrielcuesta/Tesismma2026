from evaluacion import verificar_reproduccion as V

FILA = {"configuracion": "gpt", "conjunto": "P6–P12", "encontradas": "55", "trampas": "105", "recall": "0.5238095238095238", "falsas_alarmas": "19",
        "espejos": "166", "brechas_total": "376", "kappa_clase": "0.26", "tiempo_s": "100"}


def test_tablas_iguales_aunque_los_floats_difieran_en_el_ultimo_digito():
    otra = {**FILA, "recall": "0.52380952380952384"}
    r = V.comparar_tablas([otra], [FILA])
    assert r["difs_clave"] == [] and r["difs_otras"] == [] and r["faltan"] == [] and len(r["filas"]) == 1


def test_una_metrica_clave_distinta_se_reporta_y_las_otras_columnas_van_aparte():
    nueva = {**FILA, "falsas_alarmas": "20", "tiempo_s": "101", "columna_nueva": "x"}
    r = V.comparar_tablas([nueva], [FILA])
    assert r["difs_clave"] == [(("gpt", "P6–P12"), "falsas_alarmas", "19", "20")]
    assert [c for _, c, _, _ in r["difs_otras"]] == ["tiempo_s"] and r["columnas_nuevas"] == ["columna_nueva"]


def test_una_fila_que_falta_o_sobra_se_informa():
    r = V.comparar_tablas([{**FILA, "conjunto": "otro"}], [FILA])
    assert r["faltan"] == [("gpt", "P6–P12")] and r["sobran"] == [("gpt", "otro")]


def test_las_metricas_clave_cubren_lo_que_pide_la_verificacion():
    for c in ("encontradas", "recall", "falsas_alarmas", "brechas_total", "precision_humana", "precision_humana_k", "kappa_clase", "criticos_encontrados"):
        assert c in V.CLAVES


ACEPTADA = [{"causa": "causa conocida", "celdas": {("gpt", "P6–P12", "falsas_alarmas"): ("19", "20")}}]


def test_una_diferencia_aceptada_con_los_valores_exactos_pasa_a_explicadas():
    r = V.comparar_tablas([{**FILA, "falsas_alarmas": "20"}], [FILA], ACEPTADA)
    assert r["difs_clave"] == [] and r["difs_explicadas"] == [(("gpt", "P6–P12"), "falsas_alarmas", "19", "20")]
    assert r["causas_explicadas"] == ["causa conocida"]


def test_la_misma_celda_con_otro_valor_sigue_siendo_diferencia():
    r = V.comparar_tablas([{**FILA, "falsas_alarmas": "21"}], [FILA], ACEPTADA)
    assert r["difs_clave"] == [(("gpt", "P6–P12"), "falsas_alarmas", "19", "21")] and r["difs_explicadas"] == [] and r["causas_explicadas"] == []


def test_el_informe_dice_igual_con_diferencia_explicada_y_no_hay_diferencias_en_la_conclusion():
    r = V.comparar_tablas([{**FILA, "falsas_alarmas": "20"}], [FILA], ACEPTADA)
    p5 = {"historico": {}, "difs": [], "n": 0, "filas": []}
    md, ok = V.informe([("c.json", "t.csv", "desc", r)], p5, "tag")
    assert ok and "**IGUAL, con 1 diferencia explicada**" in md and "Causa conocida y aceptada: causa conocida" in md
    assert "sin explicar: ver arriba" not in md and "salvo 1 diferencia explicada y aceptada" in md


def test_la_diferencia_aceptada_de_v1_cubre_solo_qwen3_8b_local():
    celdas = V.ACEPTADAS["evaluacion/config_final.json"][0]["celdas"]
    assert celdas == {("qwen3:8b local", "P1–P2 desarrollo", "falsas_alarmas"): ("12", "13"), ("qwen3:8b local", "P1–P4 total", "falsas_alarmas"): ("32", "33")}
