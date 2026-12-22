# Icarus tracker insert · Hammond 1554E2GYCL

**Revision 2** uses four M2 machine screws and a wider tray to reduce movement. Print the gauges first, then replace the tray and deck together. The battery keeper from revision 1 still fits. All dimensions are in millimetres.

![Assembly and component layout](assembly.png)

## What to print

| File | Use |
| --- | --- |
| [01 Case gauge](print/01_case_gauge.stl) | Check the outline at the intended tray depth. The triangular hole faces the M8 nuts. |
| [02 PCB gauge](print/02_pcb_gauge.stl) | Test the four screw bosses, hole fit and board clearances. USB faces the open end. |
| [03 Tray](print/03_tray.stl) | Slide the battery in from the USB end. The two wings locate the tray in the side recesses. |
| [04 Deck](print/04_deck.stl) | Carries the board and antennas. Four tall stops take the lid load. |
| [05 Keeper](print/05_keeper.stl) | Print flat. Stand the 22 mm edge across the groove to retain the pack. |

## Enclosure fit

![Two tray outlines over a section through the Hammond base](fit.png)

The [Hammond drawing](https://www.hammfg.com/pdf/1554E.pdf) gives a 90 × 90 outside footprint, 77 × 77 lid screw spacing and 60.5 closed height. Several 1554E versions share these dimensions. Check the case label to identify the exact [1554E2GYCL variant](https://www.hammfg.com/part/1554E2GYCL).

The [1554E2GYCL STEP](https://ftp.automationdirect.com/support/drawings/3d/step/1554E2GYCL.STEP) and [1554E2GY STEP](https://ftp.automationdirect.com/support/drawings/3d/step/1554E2GY.STEP) downloads were identical. Both identify 1554E2GY in the header. The base and lid were sectioned separately, excluding the optional steel mounting panel. The added bolts and nuts are absent from the STEP model.

The new footprint measures 82.3 across the wings, 63.1 across the ends and 70.2 north to south. Wings span 43.2 along Y. The M8 edge remains at Y = +29.1. At the nominal tray bottom, 10.1 above the case floor, the CAD gives 0.43 clearance on each side and about 0.48 at each shoulder and the USB wall. A 6.6-wide central notch clears the pair of ribs. The cavity widens towards the lid. The installed foam height, moulding and print tolerances will affect actual play.

## Board hardware

- Four **M2 × 6 mm machine screws** measured under the head. Use compact pan heads around 4 mm across. Check clearance by the SIM holder.
- Four **ruthex RX-M2x4 heat-set inserts**, plus spares for the gauge. The [insert datasheet](https://www.igo3d.com/mediafiles/Sonstiges/Ruthex/ruthex_Datenblatt_RX-Serie.pdf) specifies a 3.2 bore and 1.3 minimum wall. Check dimensions before substituting another insert.
- Thin insulating washers if required. Check for electrical clearance above and below the board.
- Double-sided insulating tape for both antennas and soft foam for the case floor.

Each 6 mm boss has a 3.2 mm blind bore, 5.6 deep, with 1.4 wall and 2.4 of solid post above the deck at the bottom. A 6 mm screw through a 1.6 board reaches 4.4 into the post, or 3.9 with a 0.5 washer. Keep the original 17.78 × 45.72 hole spacing and 8 mm seat height. Verify clearance for components on the underside of the board against the larger bosses.

## Cura profile for PLA

[Download the Ender-3 V3 SE profile](cura/Ender-3-V3-SE-Icarus-PLA-0.20.curaprofile) or extract it from the [print package](Icarus-1554E2GYCL-R2.zip). On GitHub choose **Download raw file** and keep the `.curaprofile` extension.

1. In UltiMaker Cura, choose **Creality Ender-3 V3 SE**, **0.4 mm Nozzle** and **Generic PLA** (1.75 mm). Keep the printer's own start and end G-code.
2. Open **Preferences → Configure Cura → Profiles → Import**. Choose the profile and activate **Icarus - Ender-3 V3 SE - PLA - 0.20 mm**.
3. Print flat as supplied at 100%. Check that the blind holes are open at the top and that the sockets underneath the deck are clear. Remove strings and first-layer spread before fitting.

| Setting | Starting value |
| --- | --- |
| Nozzle and bed | 205 °C first layer, then 200 °C. Bed 60 °C throughout. Adjust for your spool. |
| Layers and walls | 0.20 mm layers, 0.40 mm line width, 4 walls, 5 top and bottom layers |
| Infill and adhesion | 25% gyroid, skirt, supports off |
| Speeds | 15 mm/s first layer, 25 mm/s outer walls, 35 mm/s inner walls, 45 mm/s infill |
| Cooling and travel | Fan off on layer 1, 100% on layer 4. Retraction 0.8 mm at 40 mm/s. |

All five models were test-sliced individually with [CuraEngine 5.14.1](https://github.com/Ultimaker/Cura/releases/tag/5.14.1) using the profile values and explicit settings for dependent defaults. Desktop import and physical testing of revision 2 remain outstanding.

## Assembly

1. **Check the case gauge.** Slide it straight past the nuts to roughly 10 mm above the flat floor, clear of the low mounting bosses. The full-width cutback faces the nuts. Check that the two ribs enter the small USB-end notch. Do not force it. Avoid scaling the whole design because that would change the board hole pattern.
2. **Fit the inserts on the bench.** Try a spare insert on the PCB gauge first. Check the printed bore and trial the board unpowered. With the deck removed and the battery and electronics well away, use a heat-set tip to seat all four inserts straight and flush. Let them cool. Confirm that all four bosses sit flat against the board without contacting components or bridging exposed conductors.
3. **Trial the empty frame.** Fit the keeper in the lower groove, then seat the deck on the four registration pins and keeper. The screws hold the board to the deck. The foam and lid retain the deck on the tray. Lift by the tray whenever the lid is open.
4. **Check the battery.** The bay remains 56.2 wide × 63.25 usable length × 21.6 high. [VCELL](https://www.vcellpower-battery.com/3.7v/3-7v-6000mah-585460-3p-lithium-polymer-battery.html) lists 54.5 × 62.5 × 17.6 while [Zaitronics](https://zaitronics.com.au/products/3-7v-6000mah-lipo-battery-lithium-polymer-585460-3p) lists 40 × 60 × 17.4. Measure the wrapped pack, seams and lead exit. Smooth all contact surfaces. Allow the pack maker's expansion clearance. Avoid squeezing or bending the pouch. Use a dummy pack for initial checks and soft side guides if required. See [VARTA pouch handling guidance](https://www.varta-ag.com/fileadmin/varta_storage/downloads/products/power/cellpac-blox/Technical_Handbook_CellPac_BLOX_Rev.2.0.pdf#page=27).
5. **Load from the USB end.** Lift off the deck, slide the battery in with leads trailing on the left, then fit the keeper. Bring the lead through the 12.5-wide open notch as the deck is lowered. Check the keeper engages both grooves and clears the wire. Leave slack at the pack exit.
6. **Mount the board and antennas.** Place the [Icarus](https://docs.actinius.com/icarus/datasheet/) USB end south. Start all screws by hand, then snug them diagonally without bending the board. Tape the active GPS patch face up on the 28 × 28 left pad and the LTE strip on the 15 × 60 right pad. Check actual sizes, cable bends and antenna supplier clearances before sticking them down. The illustration uses 25 × 25 GPS and 14 × 58 LTE examples. Allow less than 16.2 total height above the pads and 7.4 above a 1.6 board. Check polarity before connecting power. The case has no external USB opening.
7. **Test before field use.** The assembly is 44.4 tall. The nominal 54.5 interior leaves 10.1 for compressed foam over the flat floor. Keep foam clear of bosses and the seal. The four round stops should just touch the lid. Confirm wires, hardware, antennas, board and battery carry no lid load. Never use lid screws to pull it shut against resistance. Shake-test with a dummy pack on the bench and inspect for movement, abrasion and loose fasteners. If needed, use thin compliant strips on the outside of the tray wings. Check PLA stability at expected enclosure temperatures before use on an animal. Retention under vibration, RF performance and sealing are unverified.

## Regenerate

With Python 3.10+, NumPy and Shapely 2.1+, edit the parameters in `holder.py`, run `python holder.py`, then `python check.py`. The checks read back all five STLs, verify manifold edges, vertex links, volume, screw bores and selected clearances against a simplified case section. The optional `python preview.py` uses Pillow and Windows Segoe UI fonts for the assembly illustration. The fit diagram records the nominal revision 2 comparison and does not update automatically.
