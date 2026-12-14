# Reusable figure elements

All defined in `tikz_styles.tex` (hub) and the files it inputs. Thermo components are in `Thermo_styles.tex`. Everything here is loaded for every book by `notesstyle.sty` (see `README.md`).

## Figure-wide rules
- Every TikZ picture in every book uses an 11 pt base font (`\small` in the 12 pt books), a 0.5 mm normal stroke, and a 2 mm by 1.5 mm `Stealth` arrowhead. Use `label small` (10 pt) for secondary labels and `label micro` (8 pt) only for compact signs/markers.
- Use the shared stroke hierarchy: `lw hair` (0.1 mm), `lw thin` (0.25 mm), `lw normal` (0.5 mm), `lw thick` (1 mm), and `lw heavy` (2 mm). Reserve the heavier weights for intentional emphasis.
- Use semantic color styles for physical quantities: force blue, reaction/contact red, moment orange, highlight dark orange, velocity green, acceleration purple, displacement magenta, and neutral geometry gray. Use the `curve 1`–`curve 6` styles for comparable data series. Colors representing material phases or distinct categories remain distinct, but should use the named palette rather than raw color literals.
- Coordinate `scale`, `xscale`, and `yscale` change geometry without changing node text or physical stroke widths unless `transform shape` is enabled. Prefer fitting plots with axis `width`/`height` and arranging diagram geometry to the available line or column width. `transform shape`, `\resizebox`, `\scalebox`, and `\adjustbox{max width=...}` also shrink text; use them only when final-size labels remain at least 8 pt and symbols stay legible. When shape scaling is intentional, compensate for its scale factor and inspect the compiled page.
- Keep arrow tips, line widths, and colors in named shared styles. A figure-specific override is an exception and should be documented at the figure.

## New in `tikz_elements.tex`
| Element | Usage | Notes |
|---|---|---|
| `\wall{A}{B}` / `\floor{A}{B}` | `\wall{(0,0)}{(0.2,2)}` | Filled black rectangle between corners |
| `\spring[opts]{A}{B}{n}` | `\spring{(0,1)}{(3,1)}{5}` | Zigzag spring; `spring amp`, `spring lead` keys. Set amp explicitly under `scale=` |
| `\dashpot[opts]{A}{B}` | `\dashpot{(0,1)}{(3,1)}` | Cylinder, piston, rod; `dashpot width` key |
| `\vessel{w}{h}` / `\pistonplate{w}{y}` | `\vessel{2}{4}` | Piston-cylinder for cycle diagrams |
| `pt node` | `\node[pt node] (C1) at (0,0) {};` | 2 mm black dot |
| `ray` | `\draw[ray,->] ...` | Wavy radiation ray |
| `field arrow` | `\draw[field arrow] ...` | Vector-field arrow |
| `\blob`, `\blobc`, `\moment` | unchanged | Moved from `main.tex` |
| `floor` node | `\node[floor,anchor=north,minimum width=3cm] at (M.south) {};` | Same solid black slab as `\floor`, as a node (0.75 cm x 0.2 cm default) |
| `spring` / `damper` path styles | `\draw[spring] (A) -- (B);` `\draw[damper] (A) -- (B);` | Path-decoration versions (from the grad notes), grey like `\spring`/`\dashpot` |
| `\currarrow{pt}{}{angle}{label}` | `\currarrow{A}{}{0}{$i$}` | Blue 1 cm current/flow arrow through a point; 2nd argument unused (from the grad notes) |
| `frame roller triangle` pic | `\pic at (0,0) {frame roller triangle};` | Roller support; moved from `main.tex` |

## Existing hub styles
- Mechanics: `force`, `force reaction`, `moment`, `\distload` (`tikz_mechanics.tex`)
- Circuits (`tikz_circuits.tex`), controls blocks (`tikz_controls.tex`), plot curves (`tikz_plots.tex`)
- Thermo: turbine, compressor, boiler, pump, condenser, throttle, flowchart blocks (`Thermo_styles.tex`)

## Thermodynamic components (`Thermo_styles.tex`, `tikz_elements_systems.tex`)
Use as node styles with the `arrow` / `rarrow` styles: `boiler`, `condenser`, `pump`, `turbine`, `compressor`, `throttle`, `heatExchange`, `co2absorber` (existing); `combustor`, `hx` (shell-and-tube), `nozzle`, `diffuser`, `mixing chamber`, `separator` (new).

## Block diagrams / transfer functions (`tikz_elements_systems.tex`)
`\tfblock{n}{pos}{label}`, `\sumnode{n}{pos}{sign W}{sign S}`, `\tap{n}{pos}`; whole diagrams `\feedbackTF{G}{H}`, `\unityTF{G}`, `\loopTF{C}{P}{H}`, `\singleTF{G}`, `\seriesFeedbackTF{C}{P}`, `\seriesFeedbackTFthree{C1}{C2}{P}`, `\cascadeTF{G1}{G2}`, `\parallelTF{G1}{G2}`, and `\classicalLoopTF` (prefilter, disturbance, and noise). The legacy `sum` style now draws a ⊗ cross.

## Conversion status
- Converted: 31 former Python-generated raster plots now use `converted_plots/*.tex`: four vector fields, ten MA303 phase portraits, and seventeen ME375 control-system plots. Include these snippets inside a minipage sized for the figure or table cell; the axis dimensions follow its `\linewidth` without scaling fonts.
- Analytic fields and the second-order root locus use pgfplots equations. Phase trajectories, step responses, Bode plots, and Nyquist branches read `converted_plots/*.dat` tables; their comment headers record the matrix or transfer function and sampling provenance. Python is not required to compile these plots.
- The original raster images and plotting scripts are retained as references, not used by the converted figures. The regression and residual plots now share `converted_plots/regression_samples.dat`: 25 explicitly synthetic samples generated with Python `random.Random(1234)`, integer `x` from 0 to 50, and `y=3*x+randint(-10,10)`. The reference line is not a fitted least-squares estimate. Run `python converted_plots/generate_regression_samples.py` from the guide root to regenerate the table. Other statistics/ML rasters without recoverable source data remain unchanged.
- Converted: ME274 `Springs.tex` (4 figures), ME365 `Translational_mechanical_Sys.tex` (spring, dashpot, floor), and ME200 `Cycles.tex` (Otto, Diesel vessels).
- Converted: 164 point nodes across ME200 and ME430 to `pt node`; 108 Green's-theorem vector-field arrows to `field arrow`; 9 ME315 radiation rays to `ray`.
- Converted: the remaining ME430 `EmissionRegulations.tex` combustion chambers and heat exchangers to `combustor` and `hx`.
- Converted: standard feedback-loop diagrams in ME375 feedback, loop-transfer, sensitivity, Nyquist, stability-margin, root-locus-controller, Smith-predictor, and frequency-domain-design sections. Specialized delay and PID multi-branch layouts remain hand-drawn, while using shared `sum` and signal styles.
- Converted: clearly identified force and moment arrows in ME270 `introduction.tex`, ME354 `Intro.tex`, and `Springs.tex` now use the semantic `force` and `moment` styles.
- Converted: the ME308 `Flow_Visualization.tex` velocity vector and ME354 `JournalBearings.tex` / `Gears.tex` force, torque, and angular-velocity arrows now use semantic shared styles.
- Converted: the 3D force diagrams in ME270 `CartVects.tex` and the spring-fiber stress vectors in ME354 `Springs.tex` now use shared vector styles.
- Existing diagrams still contain local color choices and coordinate scaling; keep domain-specific flow, heat-transfer, circuit, material, and data-series colors where they carry meaning, and migrate them to a named semantic style when each figure is revised.
