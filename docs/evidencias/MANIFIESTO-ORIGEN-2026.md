# Manifiesto de origen de evidencias P01–P19

El paquete original `Informe(1).zip`, facilitado para la revisión, contiene **165 archivos** (159 PNG, 2 JPEG, 2 XML, 1 JSON y 1 CSV), distribuidos entre P01–P19 y dos imágenes adicionales. Su SHA-256 es:

`78acd70d2693ba96d8da9f330566830b1bc143e5ad3cbdf73befbd87d829ec26`

**Importante:** este archivo es un **manifiesto**, no la publicación de las imágenes. Los originales se custodian fuera de GitHub. El ZIP también contiene exportaciones XML de OPNsense que pueden incorporar claves privadas, hashes y otros secretos: **no subirlas**.

La siguiente selección de 23 capturas originales representa las 19 pruebas y ha sido cotejada por nombre, tamaño y SHA-256 contra el ZIP. No acredita por sí sola todas las verificaciones descritas en cada prueba.

| Prueba | Nombre real en ZIP | Bytes | SHA-256 |
|---|---|---:|---|
| P01 | `P01_EV03_lldp_topologia_sw-cpd.png` | 9519 | `39d4fd98f98eb2b9c7f2ce7e924c516eee694d1f574104f9e4268a2327171f23` |
| P02 | `P02_EV01_vlans_sw-cpd.png` | 10265 | `1ea8578ed787acfab2cecbebd4b8b11ef03d282209f1d6daf93b1a9eb941e10f` |
| P03 | `P03_EV01_trunk_opnsense_sw-cpd.png` | 4119 | `519ecc2316aa142813f6ddc5ee2826ffb91d139c5c16c435b24481c36fdb4077` |
| P04 | `P04_EV01_trunk_sw-pb_01.png` | 3774 | `6f75675f98e32a7a5e3ec08c44ceec590b764f3d820cc6e67d9a4da5e08a469c` |
| P05 | `P05_EV02_acceso_gestion_sw-cpd.png` | 178602 | `22d9de8c6304d2969dacb59e100e961ec162c2c8e401a7090da0c050100edd72` |
| P06 | `P06_EV05_leases_dhcp_opnsense.png` | 121886 | `9c9edb88fa29e47d66074b3f77ef9a1eb4b1e74c9dc601e527ee5b509851a251` |
| P07 | `P07_EV07_localizacion_dc_nltest.png` | 39280 | `e0937c38e253b9759eef982ea349037470598d12026baf4b86c4a5abd7857e12` |
| P08 | `P08_EV05_testjoin_samba_ad.png` | 9176 | `46a9673cd480afd49b1d1656a28de0a547949dacd72342b7a58c7c8cd33fe3e0` |
| P09 | `P09_EV05_acceso_recurso_policia.png` | 53366 | `da3ddb878794ff275acc55ab688430ea629154b68f43d68b08349c869836e034` |
| P10 | `P10_EV02_acceso_denegado_recurso_policia.png` | 26601 | `2c51c884d0b4a4f6de5454fa1d098b83be741a91416d57191946bc4110380cd0` |
| P11 | `P11_EV05_ssh_administrativo_srv-fs01.png` | 104712 | `a9c1fa0acdc80c5ddb720a016eef871dc6c9b385776305fdf7f8d3824718fcdd` |
| P12 | `P12_EV02_bloqueo_gestion_desde_urbanismo.png` | 71893 | `c7cf271b98fb329526c017f5293f64719fa6f2316d351772fde470639e11c1a9` |
| P12 | `P12_EV04_servicio_smb_permitido_urbanismo.png` | 21832 | `8c5625b40829ded2ada672c0581387b32a27c3b673c82a67d7e9bf01e324cbcd` |
| P13 | `P13_EV04_trabajo_pcit_procesado_prn01.png` | 149375 | `b57c6718007b1f98abca6e56274a0f33586c4b025cd1dcbed25010b71f75771d` |
| P14 | `P14_EV03_bloqueo_redes_internas_01.png` | 73853 | `2ed12fd8342a3b4562c0cb11240d461b5937ec56ce9cd8b8be4f12fc747afb73` |
| P15 | `P15_EV05_dmz_wifi_corporativa.png` | 21572 | `a61699a31fce4f984e24d6e49a7fbb719441cb38244438a49fc57ec0fa6afdc2` |
| P16 | `P16_EV01_identidad_servicios_web01.png` | 28399 | `2b619c6e0228d3b79afdb282d9c44811d7d2db103d394cc5dc0b091e06a8c719` |
| P16 | `P16_EV02_aislamiento_dmz_red_interna.png` | 76417 | `8cbd59f98ccefc83c1f0dd9bea0bb5bfde521273619741c7e15587909eea47f6` |
| P16 | `P16_EV03_identidad_cliente_externo.png` | 84100 | `e819d6868d3714026a60c07de6e1c85aaf3df93bc506c0d37b6d26023b0d65dc` |
| P17 | `P17_EV02_acceso_smb_vpn_01.png` | 33247 | `5b77fd578f787ec3aee331bdbe736f963699aac34a4dbe51e60b635f9903ffbd` |
| P18 | `P18_EV02_grupo_gateway_failover.png` | 48568 | `d5ee4f836d121c8419ca299556b0c625de284717db8cf443da6999465a6f4741` |
| P18 | `P18_EV05_conectividad_wan_backup.png` | 94976 | `d32e9cd1019ccd83f666a97e9613771f80b21b390e48c51193863d18348c7f8a` |
| P19 | `P19_EV08_backup_configuracion_opnsense.png` | 122089 | `e3d5844497b01b177ec277034a7227352c58e3dfbdbd44f3d77d2fab97964cce` |

### Interpretación

- **P12:** una conexión TCP fallida no identifica por sí misma la regla de firewall causante; no atribuir un registro `BLOCK` que no esté conservado.
- **P15:** `Test-NetConnection` hacia TCP/443 no prueba una negociación TLS completa.
- **P16:** resultado PARCIAL; las tres imágenes no acreditan publicación HTTPS exterior extremo a extremo.
- **P18:** conmutación funcional observada, no tiempos de recuperación medidos.
- **P19:** copia de configuración y documentación; no restauración integral desde cero.

Para inventariar todo el ZIP de manera reproducible (sin extraer imágenes), ejecutar `python scripts/inventariar_zip_evidencias.py /ruta/Informe.zip --salida inventario.csv`.

**Custodia:** no compartir originales completos ni XML/JSON/CSV exportados por el firewall sin revisión manual de secretos. La selección que se entregue al tribunal deberá ser examinada visualmente y compartida por un canal con acceso controlado.
