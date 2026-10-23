# Deliverable 2 — Master Property & Component Taxonomy

**Version:** v0.3 Phase 1 · **Date:** 2026-10-16 · **Status:** inventory (defines *what Claim Engine must know* — not yet the knowledge itself)
**Rule:** this taxonomy is the scaffold. A taxonomy entry ≠ developed knowledge. Status markers show where authored source-verified knowledge exists vs. where it is a gap. Status legend as in the [gap audit](01-gap-audit-v0.2-to-v0.3.md): `⚫ Not Covered · 🟡 Foundational · 🟠 Developing · 🔵 Source-Verified`.

**Reuse model (avoid duplication):** a **foundational component playbook** (e.g., "asphalt shingle roof") is written once and **referenced** by many property types; a **property-specific extension** (e.g., "condo roof — master-vs-unit responsibility") captures only what differs. Most matrix cells resolve to *foundational + thin extension*, not a new full playbook.

---

## PART 1 — PROPERTY-TYPE TAXONOMY

### 1A. Residential
| Code | Type | Distinctive knowledge needs | Status |
|---|---|---|---|
| R01 | Single-family | baseline HO-3/HO-5; A/B/C/D structure | 🟡 (perils deep, property-extension pending) |
| R02 | Duplex/triplex/fourplex | owner vs. tenant portions; shared assemblies | ⚫ |
| R03 | Townhouse | party walls; shared roof/structure | ⚫ |
| R04 | Condominium / HO-6 unit | **master-policy vs. unit "walls-in"**; bare-walls vs. all-in; loss assessment | ⚫ (high priority) |
| R05 | HOA / condo common elements | association master policy; common vs. limited-common | ⚫ |
| R06 | Multifamily / apartment building | commercial-style valuation; loss of rents; many units | ⚫ |
| R07 | Rental home / investment | **landlord policy (DP-1/2/3)**; fair rental value; no ALE (loss of rents instead) | ⚫ |
| R08 | Manufactured / modular | HUD-code; tie-downs; specialized valuation/ACV; wind | ⚫ |
| R09 | Mobile home | mobile-home policy forms; total-loss valuation | ⚫ |
| R10 | Luxury / custom | high-value forms; agreed value; appraisal; specialty finishes | ⚫ |
| R11 | Historic home | code/ordinance + preservation; like-for-like material difficulty | ⚫ |
| R12 | Log home | log-specific moisture/char/repair; chinking | ⚫ |
| R13 | Vacation / seasonal / secondary | occupancy/vacancy; seasonal | ⚫ |
| R14 | Mixed residential/commercial | split occupancy; which form governs | ⚫ |
| R15 | Under construction / renovation | **builder's risk**; vacancy carve-outs | ⚫ |
| R16 | Vacant / temporarily unoccupied | **vacancy clause** (fire 15% / exclusions >60 days) | 🟡 (covered within fire playbook) |

### 1B. Commercial
| Code | Type | Distinctive knowledge needs | Status |
|---|---|---|---|
| C01 | Office | TI&B; BI; tenant vs. landlord | ⚫ |
| C02 | Retail / shopping center | stock; signage; co-tenancy; BI | ⚫ |
| C03 | Restaurant / commercial kitchen | **kitchen equipment, hood/suppression, refrigeration, spoilage, BI** | ⚫ (acceptance-criteria scenario) |
| C04 | Hotel / hospitality | per-room downtime; BI/extended; closure | ⚫ |
| C05 | Warehouse / distribution | racking; stock; low-slope roof; BI | ⚫ |
| C06 | Manufacturing / industrial | process equipment; machinery breakdown; BI/CBI | ⚫ |
| C07 | Medical / clinic / hospital | specialized equipment; contamination; continuity | ⚫ |
| C08 | School / childcare / institutional | occupancy restrictions; code | ⚫ |
| C09 | Self-storage | tenant goods; limited liability | ⚫ |
| C10 | Auto repair / dealership | inventory; lifts; environmental | ⚫ |
| C11 | Gas station / c-store | fuel systems; environmental; canopy | ⚫ |
| C12 | Grocery / supermarket | **refrigeration/spoilage**; stock; BI | ⚫ |
| C13 | Cold storage / food production | refrigeration failure; spoilage; contamination | ⚫ |
| C14 | Data center / technology | equipment; continuity; contingent BI | ⚫ |
| C15 | Laboratory | specialized equipment; contamination | ⚫ |
| C16 | Gym / fitness / entertainment venue | equipment; occupancy; BI | ⚫ |
| C17 | Church / religious | valuation; specialty; historic | ⚫ |
| C18 | Agricultural / farm | outbuildings; equipment; livestock (if covered) | ⚫ |
| C19 | High-rise | curtain wall; elevators; vertical systems; evacuation | ⚫ |
| C20 | Mixed-use | multiple occupancies; apportionment | ⚫ |
| C21 | Commercial condo | master-vs-unit (commercial) | ⚫ |
| C22 | Builder's-risk / construction site | course-of-construction; soft costs | ⚫ |
| C23 | Specialized industrial | process-specific | ⚫ |

**Cross-cutting coverage dimensions to carry per property:** ownership/insurable interest, occupancy/vacancy, master vs. unit, landlord vs. tenant, applicable form (HO/DP/CP/BOP/builder's-risk), endorsements, BI/loss-of-rents where applicable.

---

## PART 2 — BUILDING-COMPONENT INVENTORY

### 2A. Roofing systems
| Component / system | Distinct damage + repairability knowledge | Status |
|---|---|---|
| Asphalt 3-tab / architectural / designer | mat fracture/bruise; test squares; matching | 🔵 (CE-KB-PA-ROOFHAIL-001) |
| Metal — standing-seam / exposed-fastener | cosmetic-vs-functional; coating puncture; seam | 🔵 (via COSMETIC playbook) / 🟡 install |
| Tile — concrete / clay | fracture=functional; interlock; discontinued | ⚫ |
| Slate | fracture; fragility; matching | ⚫ |
| Wood shake / shingle | split; fresh-fracture; fragility | ⚫ (flagged research gap) |
| TPO / PVC / EPDM (single-ply) | membrane splits/punctures; seam failure; **NOT asphalt rules** | ⚫ (priority) |
| Modified bitumen / BUR | blistering; ply separation; aggregate | ⚫ |
| SPF (spray foam) | coating failure; recoat | ⚫ |
| Green / vegetative roof | drainage; membrane below | ⚫ |
| Roof coatings | adhesion/weathering | ⚫ |
| Low-slope commercial system (assembly) | ponding; drainage; insulation; wind-uplift | ⚫ (acceptance scenario #7) |
| Decking / sheathing | re-nailing; deterioration | 🟡 (within O&L) |
| Underlayment / ice-water barrier | code (R905.1.2) | 🔵 (within O&L) |
| Flashing / valleys / ridge/hip / coping / edge metal | failure points; water intrusion | 🟡 |
| Roof vents / skylights / penetrations / drains / scuppers | leak paths | ⚫ |
| Gutters / downspouts / fascia / soffit | collateral; soft-metal | 🟡 |
| Parapets | masonry/coping; water | ⚫ |
| Roof-mounted HVAC / solar + mounts | wind; detach/reset; electrical | ⚫ |
| Roof insulation / vapor control | wet insulation replacement | 🟡 |

### 2B. Exterior envelope
Vinyl / fiber-cement / wood / aluminum-steel siding · brick veneer · masonry · stucco · **EIFS** · stone veneer · curtain wall · storefront glazing · windows/doors/frames · garage doors · sliding doors · exterior trim · balconies · decks · porches · patios · railings · exterior stairs · awnings/canopies · shutters · exterior waterproofing · sealants/expansion joints · foundation walls · retaining walls · exterior drainage. **Status: ⚫ Not Covered** (matching playbook touches siding; no envelope-component playbooks). *Priorities: siding families + matching; EIFS/stucco water intrusion; windows/doors envelope.*

### 2C. Interior components
Drywall/plaster · insulation · framing · ceilings/suspended-ceiling · flooring families (hardwood / engineered / laminate / **LVP** / ceramic-porcelain / natural stone / carpet+pad) · subfloors · cabinets/built-ins · countertops · interior doors/trim · staircases · millwork · wall coverings · paint/finishes · fireplaces/chimneys · waterproofing membranes · bathrooms/showers · kitchens · laundry · basements · crawlspaces · attics · common areas · commercial TI. **Status: 🟡 Foundational** (covered within water/fire/contents scope; no component-level repairability playbooks). *Priorities: flooring families (repairability/matching), cabinetry (water swelling), drywall tear-out lines.*

### 2D. Structural systems
Foundations (slab-on-grade / pier-and-beam / footings / piles-deep / foundation walls) · retaining structures · framing (wood / steel / reinforced concrete / masonry load-bearing) · roof & floor trusses · joists · beams · columns · shear walls · lateral bracing · connections/fasteners · structural decks · parking garages · elevated slabs · balconies/cantilevers · pre-engineered metal buildings · industrial structural. **Status: 🔵 at the forensic-engineering level** ([CE-KB-ENG-STRUCT-001](../playbooks/CE-KB-ENG-STRUCT-001.md)) — mechanisms, assessment, repair-vs-replace, PE-stamp limit. *Gaps: component-specific repair detail; retaining-wall/balcony/deck/pre-engineered-metal/industrial pathways.*

### 2E. MEP & specialty systems
Supply/drain plumbing · sewer/septic · water heaters · boilers · furnaces · A/C · heat pumps · rooftop HVAC · chillers · cooling towers · ductwork · ventilation · electrical panels · switchgear · transformers · generators · wiring/branch circuits · lighting · fire alarms · sprinkler/fire-suppression · elevators/escalators · building automation · security/access · refrigeration · commercial kitchen equipment · industrial machinery · process piping · compressed air · specialized medical equipment · data/telecom. **Status: ⚫ Not Covered** (plumbing as a *water source* only, within the water playbook). *Priorities: HVAC smoke-contamination (links smoke playbook); electrical surge/lightning; equipment breakdown; refrigeration/spoilage (commercial).*

---

## PART 3 — DETACHED STRUCTURES, EXTERIOR IMPROVEMENTS & LANDSCAPING
**Dedicated category (per directive — not a footnote). Status: ⚫ Not Covered across the board.** Coverage question for each: **Coverage B (Other Structures) / commercial property / specific endorsement / debris-removal / landscaping sublimit** — and **do not assume every exterior item is insured.**

| Band | Items | Key coverage/knowledge anchors |
|---|---|---|
| Detached buildings | detached garage, workshop, shed, barn, guest house/ADU, pool house, carport, detached office, storage building, detached commercial, agricultural outbuilding | **Coverage B** (typ. 10% of Cov A) or scheduled; same perils as the dwelling; separate deductible possible |
| Outdoor improvements | wood/vinyl/metal/masonry **fences**, gates + automated systems, retaining/freestanding walls, driveways/walkways/sidewalks/pavers, patios, outdoor kitchens, fire pits, pergolas/gazebos, decks, docks/piers, outdoor lighting, signs/monument signs, parking lots, loading docks | often **Other Structures** or **special sublimits**; some excluded (e.g., certain fences/pavements under some forms); **matching**/line-of-sight applies |
| **Pools & spas** | in-ground/above-ground, concrete/fiberglass/vinyl shells, decking, coping, tile, liners, pumps/filters/heaters, plumbing, electrical/controls, automated covers, enclosures/screens, hot tubs/spas, water features | **freeze** (equipment/plumbing), structural movement, impact, **enclosure wind** (acceptance scenario #1/#10); equipment = possible equipment-breakdown; concealed underground plumbing |
| Trees / landscaping / grounds | fallen trees, damaged standing trees, shrubs, sod/lawns, flower beds, **irrigation**, landscape lighting, decorative trees, grading/drainage, erosion, **debris/tree removal**, stump removal, arborist, root-related structural | **tree-removal sublimits** (often only if the tree hits a covered structure); landscaping sublimit (e.g., $500/tree, % cap); many **exclusions**; debris-removal provisions |

---

## PART 4 — PRIORITIZATION (frequency × severity × current gap)
**Tier 1 (build next):** condo master-vs-unit (R04/R05); metal/tile/low-slope roofing (2A); siding families + matching (2B); detached structures + pools (Part 3); ALE library; freeze/burst + sewer backup.
**Tier 2:** flooring/cabinetry interior repairability; HVAC/electrical/equipment-breakdown (2E); commercial restaurant/warehouse/grocery (C03/C05/C12) + BI.
**Tier 3:** hurricane/flood/CAT; manufactured/historic/log homes; retaining-wall/balcony/pre-engineered-metal engineering; remaining perils.

**Reuse note:** build the **component foundational playbook** once (e.g., "LVP flooring repairability," "vinyl fence," "in-ground pool shell"); attach thin **property extensions** (condo, commercial, manufactured) rather than duplicating. The [scenario inventory](03-scenario-inventory.md) maps which foundational playbooks each acceptance scenario invokes.
