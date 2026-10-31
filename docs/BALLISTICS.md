# Баллистические профили и таблица техники

В универсальных файлах [`sights/ACO_Minimal.blk`](../sights/ACO_Minimal.blk) и [`sights/ACO_Field.blk`](../sights/ACO_Field.blk) блок `ballistics` **не используется намеренно**: как указано в официальной вики, привязка к конкретным снарядам делает баллистическую сетку бесполезной или неверной на другой технике. Вместо этого `ACO_Field` использует стандартный блок `crosshair_distances`, для которого игра сама берёт баллистику выбранного снаряда.

Ниже собраны **подтверждённые** значения `bulletType` и `speed` для репрезентативных танков (выгружены напрямую из игровых файлов орудий скриптом [`tools/extract_ballistics.py`](../tools/extract_ballistics.py) по датамайну `gszabi99/War-Thunder-Datamine`, коммит `5e2e2c6` от 30.10.2026), на случай если понадобится собрать специализированный пресет с фиксированными шкалами под конкретную машину.

## 1. Подтверждённые данные снарядов (Cold War / Early MBT)

| Машина (ID) | Файл орудия | Блок снаряда | Снаряд (`bulletName`) | `bulletType` | `speed` (м/с) | Статус проверки в игре |
|---|---|---|---|---|---|---|
| `ussr_t_55a` | `100mm_D10T2S_user_cannon.blk` | `<default>` | `100mm_zbm8` (3БМ8) | `"apds_tank"` | `1415.0` | Ожидает проверки (T-F2) |
| `ussr_t_55a` | `100mm_D10T2S_user_cannon.blk` | `100mm_ussr_3BK25` | `100mm_3bm25` (3БМ25) | `"apds_fs_tungsten_small_core_tank"` | `1430.0` | Ожидает проверки (T-F2) |
| `ussr_t_55a` | `100mm_D10T2S_user_cannon.blk` | `100mm_ussr_3BK17M` | `100mm_3bk_17m` (3БК17М) | `"heat_fs_tank"` | `1085.0` | Ожидает проверки (T-F2) |
| `ussr_t_55a` | `100mm_D10T2S_user_cannon.blk` | `100mm_ussr_BR412D` | `100mm_br_412d` (БР-412Д) | `"apcbc_tank"` | `887.0` | Ожидает проверки (T-F2) |
| `ussr_t_55a` | `100mm_D10T2S_user_cannon.blk` | `100mm_ussr_HE` | `100mm_of_412` (ОФ-412) | `"he_frag_tank"` | `900.0` | Ожидает проверки |
| `ussr_t_62` | `115mm_U5TS_user_cannon.blk` | `<default>` | `115mm_3bm4` (3БМ4) | `"apds_fs_full_body_steel_tank"` | `1615.0` | Ожидает проверки |
| `ussr_t_62` | `115mm_U5TS_user_cannon.blk` | `115mm_ussr_APDS_FS` | `115mm_3bm3` (3БМ3) | `"apds_fs_tungsten_small_core_tank"` | `1615.0` | Ожидает проверки |
| `ussr_t_62` | `115mm_U5TS_user_cannon.blk` | `115mm_ussr_HEAT_FS` | `115mm_3bk_4` (3БК4) | `"heat_fs_tank"` | `950.0` | Ожидает проверки |
| `ussr_t_62` | `115mm_U5TS_user_cannon.blk` | `115mm_ussr_HE` | `115mm_3of_11` (3ОФ11) | `"he_frag_fs_tank"` | `905.0` | Ожидает проверки |
| `us_m60a1` | `105mm_M68_M60A1_user_cannon.blk` | `<default>` | `105mm_m728` (M728) | `"apds_l15_tank"` | `1426.0` | Ожидает проверки (T-F2) |
| `us_m60a1` | `105mm_M68_M60A1_user_cannon.blk` | `105mm_usa_M735_APDS_FS` | `105mm_m735` (M735) | `"apds_fs_tungsten_l10_l15_tank"` | `1501.14` | Ожидает проверки |
| `us_m60a1` | `105mm_M68_M60A1_user_cannon.blk` | `105mm_usa_HEAT_FS` | `105mm_m456` (M456) | `"heat_fs_tank"` | `1173.5` | Ожидает проверки (T-F2) |
| `us_m60a1` | `105mm_M68_M60A1_user_cannon.blk` | `105mm_usa_HESH` | `105mm_m393a2` (M393A2) | `"hesh_tank"` | `731.5` | Ожидает проверки |
| `germ_leopard_1a5` | `105mm_L7A3_Radpanzer_user_cannon.blk` | `<default>` | `105mm_dm12` (DM12) | `"heat_fs_tank"` | `1173.5` | Ожидает проверки |
| `germ_leopard_1a5` | `105mm_L7A3_Radpanzer_user_cannon.blk` | `105mm_NATO_APDS_FS` | `105mm_dm23` (DM23) | `"apds_fs_tungsten_l10_l15_tank"` | `1455.0` | Ожидает проверки |
| `germ_leopard_1a5` | `105mm_L7A3_Radpanzer_user_cannon.blk` | `105mm_DM33_APDS_FS` | `105mm_dm33` (DM33) | `"apds_fs_long_tank"` | `1455.0` | Ожидает проверки |
| `germ_leopard_1a5` | `105mm_L7A3_Radpanzer_user_cannon.blk` | `105mm_usa_HESH` | `105mm_dm502` (DM512) | `"hesh_tank"` | `731.5` | Ожидает проверки |
| `uk_chieftain_mk_3` | `120mm_OBL_Tk_L11_user_cannon.blk` | `<default>` | `120mm_l15a3` (L15A3) | `"apds_l15_tank"` | `1371.6` | Ожидает проверки |
| `uk_chieftain_mk_3` | `120mm_OBL_Tk_L11_user_cannon.blk` | `120mm_britain_L23_APDSFS` | `120mm_l23a1` (L23) | `"apds_fs_long_tank"` | `1535.0` | Ожидает проверки |
| `uk_chieftain_mk_3` | `120mm_OBL_Tk_L11_user_cannon.blk` | `120mm_britain_L37A7_HESH` | `120mm_l37a7` (L31A7) | `"hesh_tank"` | `670.0` | Ожидает проверки |
| `fr_amx_30` | `105mm_CN_105_F1_user_cannon.blk` | `<default>` | `105mm_occ_f1` (OCC 105 F1) | `"heat_tank"` | `1000.0` | Ожидает проверки |
| `fr_amx_30` | `105mm_CN_105_F1_user_cannon.blk` | `105mm_fr_CN105_APDSFS` | `105mm_ofl_105_f1` (OFL 105 F1) | `"apds_fs_long_tank"` | `1525.0` | Ожидает проверки |
| `fr_amx_30` | `105mm_CN_105_F1_user_cannon.blk` | `105mm_fr_CN105_HE` | `105mm_oe_f1_mle60` (OE 105 F1) | `"he_frag_tank"` | `700.0` | Ожидает проверки |
| `ussr_t_72a` | `125mm_2A46M_user_cannon.blk` | `<default>` | `125mm_3bk_12m` (3БК12М) | `"heat_fs_tank"` | `905.0` | Ожидает проверки |
| `ussr_t_72a` | `125mm_2A46M_user_cannon.blk` | `125mm_ussr_APDS_FS` | `125mm_3bm9` (3БМ9) | `"apds_fs_full_body_steel_tank"` | `1800.0` | Ожидает проверки |
| `ussr_t_72a` | `125mm_2A46M_user_cannon.blk` | `125mm_ussr_3BM15_APDS_FS` | `125mm_3bm22` (3БМ22) | `"apds_fs_tungsten_small_core_tank"` | `1760.0` | Ожидает проверки |
| `ussr_t_72a` | `125mm_2A46M_user_cannon.blk` | `125mm_ussr_3OF26_HE` | `125mm_3of_26` (3ОФ26) | `"he_frag_fs_tank"` | `850.0` | Ожидает проверки |

> **Нюанс датамайна:** в `105mm_M68` и `120mm_L11` используется `bulletType = "apds_l15_tank"`, а в `125mm_2A46M` для 3БМ42 — `"apds_fs_tungsten_caliber_fins_tank"`. На русской вики в таблице типов эти две строки не перечислены (список на вики неполный), но именно они лежат в актуальных `.blk` орудий игры.

## 2. Матрица целевых машин для игровых испытаний

Ни одна машина пока не имеет статуса «Проверено в игре» — таблица заполняется по результатам [TEST_PLAN.md](TEST_PLAN.md).

| Профиль | Машина | ID | Кратность оптики | Статус в игре | Примечание |
|---|---|---|---|---|---|
| `ACO_Minimal` | M1A2 Abrams | `us_m1a2_abrams` | 3.0x–10.0x | НЕ ПРОВЕРЕНО | Проверка отсутствия шкалы дальности, читаемости точки и теплака |
| `ACO_Minimal` | Leopard 2A6 | `germ_leopard_2a6` | 4.0x–12.0x | НЕ ПРОВЕРЕНО | Проверка на высокой кратности (12x) |
| `ACO_Minimal` | Т-80У | `ussr_t_80u` | 3.6x–12.0x | НЕ ПРОВЕРЕНО | Проверка с лазерным дальномером и ПТУР |
| `ACO_Field` | Т-55А | `ussr_t_55a` | 3.5x–7.0x | НЕ ПРОВЕРЕНО | Проверка пересчёта автошкалы при смене 3БМ25 / БР-412Д / 3БК17М |
| `ACO_Field` | M60A1 (AOS) | `us_m60a1` | 8.0x фикс. | НЕ ПРОВЕРЕНО | Проверка стадиаметрической шкалы и APDS/HEAT-FS/HESH |
| `ACO_Field` | Leopard 1A5 | `germ_leopard_1a5` | 8.0x–16.0x | НЕ ПРОВЕРЕНО | Проверка плотности рисок на 8x и 16x |

## 3. Как выгрузить данные для любого другого танка

```bash
python3 tools/extract_ballistics.py --datamine /path/to/War-Thunder-Datamine <unit_id_1> <unit_id_2>
```

Если нужен индивидуальный прицел с постоянными шкалами `ballistics { bullet { ... } }` для одной конкретной машины (положив файл в `UserSights/<unit_id>/`), используй точную пару `bulletType` и `speed` из выгрузки выше и прогони файл через `python3 tools/validate_blk.py`.
