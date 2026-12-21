# Icarus tracker insert · Hammond 1554E2GYCL

**Fit prototype, revision 1.** All dimensions are in millimetres. The meshes have been checked digitally. Physical fit, clip durability, cable clearances, RF performance and enclosure sealing remain untested.

![Exploded view of the insert and lid-side layout](assembly.png)

## What to print

Use the files in `print/` at 100% in millimetres. Print one of each in its supplied orientation. Start with the two small gauges. They can be discarded after fitting.

| File | Use |
| --- | --- |
| 01_case_gauge.stl | Test the stepped outline, fit past the M8 hardware and alignment with the tray pins. The small triangular hole goes north. |
| 02_pcb_gauge.stl | Check four locating pegs, seats and edge clips with the actual bare board. The open end faces the USB port. |
| 03_tray.stl | Base with smooth floor, open south end and four tapered registration pins. |
| 04_deck.stl | Top plate with blind sockets underneath, cable notch, PCB clips, antenna pads and four tall lid stops. |
| 05_keeper.stl | Removable end stop. Print flat and stand it upright with its 22 mm side across the slot. |

## Cura profile for PLA

[Download the Ender-3 V3 SE profile](cura/Ender-3-V3-SE-Icarus-PLA-0.20.curaprofile) or use the copy in the `cura` folder of the [print package](Icarus-1554E2GYCL.zip). On GitHub, open the profile and click **Download raw file**. Keep the `.curaprofile` extension.

1. In UltiMaker Cura, select **Creality Ender-3 V3 SE**, **0.4 mm Nozzle** and **Generic PLA** (1.75 mm). The profile uses the printer's existing start and end G-code.
2. Open **Preferences → Configure Cura → Profiles → Import**. Choose the `.curaprofile` file and activate **Icarus - Ender-3 V3 SE - PLA - 0.20 mm**. Check that existing overrides have not changed the settings below.
3. Slice the two gauges first, flat as supplied at 100%. In **Preview**, check all four clip lips and pegs. Try the gauge with the unpowered board before printing the full deck. Ease the PLA clips apart gently and stop if they whiten or crack.

| Setting | Starting value |
| --- | --- |
| Nozzle and bed | 205 °C on the first layer, then 200 °C. Bed 60 °C throughout. Adjust to the spool's range. |
| Layers and walls | 0.20 mm layers, 0.40 mm line width, 4 walls, 5 top and 5 bottom layers |
| Infill and adhesion | 25% gyroid, skirt, supports off |
| Speeds | 15 mm/s first layer, 25 mm/s outer walls, 35 mm/s inner walls, 45 mm/s infill |
| Cooling and travel | Fan off on layer 1, reaching 100% on layer 4. Retraction 0.8 mm at 40 mm/s. |

The deck bridges the short socket openings and the clip lips overhang by about 1 mm. Bridge settings are enabled and small features print more slowly. Check for strings, rough surfaces and first-layer spread before fitting. If the box will sit in direct sun, check the PLA's heat resistance against the temperature inside the closed enclosure before field use.

The profile targets [Cura 5.14.1](https://github.com/Ultimaker/Cura/releases/tag/5.14.1) and its [Ender-3 V3 SE definition](https://github.com/Ultimaker/Cura/blob/5.14.1/resources/definitions/creality_ender3v3se.def.json). All five models were test-sliced individually with CuraEngine 5.14.1 using the profile values and explicit settings for dependent defaults. Cura desktop import and physical printing remain untested.

## Fit in this order

1. **Identify the sides.** The box is square externally. Align the two wide wings with the side recesses. The two nuts must face the short end of the gauge with the triangular hole. The long end faces south, towards USB. Push the gauge straight down past the hardware, keeping both wings centred. It should pass easily with no twisting. The gauge checks the outside outline only. Inspect any hardware extending over its hollow centre.
2. **Check the board while unpowered.** Line the holes up with the four pegs on the PCB gauge. Ease the side clips out slightly, then lower the board onto all four seats. The pegs locate the board and the hooks retain its edges. Check the hooks clear the solder pads, headers, battery connector and other parts. Release the hooks before lifting. Stop if anything binds, the board flexes or a clip cracks. If the far holes differ, adjust the model before printing the deck.
3. **Trial the empty assembly.** Check the keeper, four registration pins and matching sockets. The deck lifts off vertically. The enclosure lid and foam hold it down in service. With the lid removed, keep the assembly level and lift by the tray. Confirm the gasket closes normally with the empty assembly and foam in place. Check movement in both axes. If necessary, use thin soft strips on the outside of the wings to control play, keeping the insertion path clear.
4. **Check the pack.** Measure the wrapped pack including seams and protection electronics. Test the slide path with a plain dummy first. Smooth the notch, keeper, rails and floor. The pouch must move freely with room for its leads and the pack maker's expansion allowance. Do not force, bend or squeeze the pouch. If it is too small to stay in place, use a correctly sized tray or soft side guides. Do not use a swollen or damaged pack.
5. **Load from the south.** Lift the deck, slide the battery in with leads trailing at the south-west corner, then seat the keeper in the floor groove. Lower the deck over the registration pins and keeper while bringing the wire through the notch to the left of USB. The open notch lets the plug stay above the deck. Check slack and strain relief. If the wire exits behind the keeper, reposition the keeper in the source or revise the route before use. Keep the lead clear of the pouch edge, clips and lid.
6. **Install the board and antennas.** Fit the board as on the gauge, then attach the antennas on the raised lands with suitable insulating adhesive. The active GPS patch faces the clear lid. Leave the clips accessible. Allow gentle cable bends and follow the antenna supplier's clearance and ground-plane instructions. Verify connector compatibility and polarity before connecting the battery. The USB port faces the south wall. There is no case cutout or allowance for a full USB plug inside the closed box.
7. **Close gently.** Put soft foam under the solid tray floor, clear of bosses and the seal. Lower the assembly squarely past the nuts. The four round posts should just touch the lid. Check that wires, USB, antennas, board and battery carry no lid load. Never use lid screws to pull the lid down against resistance. Check the pack cannot shift or suffer abrasion before field use.

## Fit assumptions and limits

| Feature | Design basis |
| --- | --- |
| Stepped footprint | 77.2 across the wings, 60.2 across the ends, 67.45 north to south. The wings span 36.4 along Y. Derived from the panel dimensions, with a simplified shoulder profile. |
| M8 wall | Full-width relief through the entire stack. North edge sits 29.1 from the case centre. Allow about 10.35 from a centred 78.91 opening or 12.36 from an 82.91 opening. Aim for **9 mm or less total inward projection** including washer, nut and exposed bolt. Measure actual hardware and verify with the gauge. This assumes bolts through the north sidewall. |
| Battery bay | 56.2 wide × 63.25 usable length to the centred keeper position × 21.6 high. Nominal pack 54.5 × 62.5 × 17.6, leaving 1.7 total in width, 0.75 in length and 4.0 in height. The 12.5-wide wire notch is open on the south edge. A different pack or protruding lead exit can change the fit. |
| Icarus | 22.85 × 50.8 outline. Assumed 1.6 board thickness, 17.78 × 45.72 hole centres and nominal 2.54 holes. Peg diameter 2.0, board underside 8 above deck. There is 7.4 from a 1.6 board's top surface to the lid plane. Allow clearance for actual components on both sides. |
| Antennas | Flat adhesive lands for GPS 27 × 27 and LTE 12 × 60 with rounded corners. The illustration shows 25 × 25 and 10 × 58 examples. Allow less than 16.2 total height above either land including adhesive and cables. Placement is provisional. |
| Lid and foam | Frame 44.4 tall. Nominal 54.5 interior leaves 10.1 over the flat floor for compressed foam. Measure locally because ribs, bosses and lid features can reduce this. Select foam by trial with an empty tray. |

## Sources

- [Hammond part page](https://www.hammfg.com/part/1554E2GYCL), [1554E drawing covering the clear lid](https://www.hammfg.com/pdf/1554E.pdf) and [1554EPL panel detail](https://cdn.automationdirect.com/static/drawings/2d/1554epl.pdf) give the internal envelope and reference panel. The exact mould draft and installed hardware have not been modelled.
- [Actinius Icarus datasheet](https://docs.actinius.com/icarus/datasheet/) gives the outline, Feather compatibility and active GPS requirement. Hole pattern inferred from the [Feather specification](https://learn.adafruit.com/adafruit-feather/feather-specification) and [reference PCB drawing, p. 44](https://www.mouser.com/datasheet/2/737/adafruit-feather-m0-adalogger-844940.pdf#page=44).
- [VCELL VP585460-3P](https://www.vcellpower-battery.com/3.7v/3-7v-6000mah-585460-3p-lithium-polymer-battery.html) gives maximum dimensions including PCM. [Zaitronics 585460-3P](https://zaitronics.com.au/products/3-7v-6000mah-lipo-battery-lithium-polymer-585460-3p) instead lists 40 × 60 × 17.4. Confirm the supplied battery. See also [VARTA pouch handling guidance](https://www.varta-ag.com/fileadmin/varta_storage/downloads/products/power/cellpac-blox/Technical_Handbook_CellPac_BLOX_Rev.2.0.pdf#page=27).

## Edit or regenerate

Use Python 3.10 or newer with NumPy and Shapely 2.1 or newer. Edit the parameters near the top of `holder.py`. X increases to the right and +Y points towards the M8 wall. Run `python holder.py` followed by `python check.py`. The checks read back the five binary files, verify connected shells, edge winding, vertex links and positive volume, and check selected nominal clearances. They do not simulate printed tolerances, loads or deformation. Recheck dimensions and interference after changes. The optional `python preview.py` uses Pillow and the Windows Segoe UI fonts to refresh the illustrated view with example components.
