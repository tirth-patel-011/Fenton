# RadonSketch × Spruce Training — Partnership Prototype

A clickable **design prototype** for the partnership pitch meeting with Spruce Training. It isn't production code: there is no backend, and the people, readings and submissions are sample data.

It is the RadonSketch × KSU prototype with the same screens and flows, rebranded with Spruce Training's real brand details.

## Open it
- **To share with the client:** send `RadonSketch-Spruce-Partnership-Prototype.html`. It's a single file with every image and font built in. Double-click it to open it offline.
- **To edit:** open `index.html` (it uses `app.js`, `styles.css` and the `assets/` folder).

It works in Chrome, Edge, Safari or Firefox, with no build step and no server.
It's designed for a 1440×900 laptop screen and scales to fit any window. Use full screen (F11 / ⌃⌘F) when presenting.

| Mode | What it shows |
|---|---|
| **Demo hub** | Two-way value diagram and the three entry points |
| **Flow A** | RadonSketch app in an iPhone frame (A1–A9). Left: jump to any screen. Right: presenter notes |
| **Flow B** | Spruce Training course portal (TalentLMS) in a browser frame. Top-right: **Learner / Instructor view**. Submission panel has a **Demo state** switch (Waiting · Synced · Manual upload) |
| **Full story** | Portal (left) and phone (right) side by side, in 11 steps with captions. Use **Next step / Back** or the **← →** keys. The dots jump to any step |

**Esc** returns to the hub from anywhere. **Reset** puts the current mode back to its starting state.

## Things worth clicking
- **Flow A:** Courses tab → **ANSI/AARST Mitigation Standard Review** → **Enroll** → **Pay** → **Start course** → video (**play**) / quiz (pick **B**, then **Check**) → Practice Lab → **Open practice project** → Radon Builder → **Move exhaust above eave** → **Generate report** → **Submit to course** (choose Sync or PDF).
- **Flow B:** **Manual upload** → click the drop zone. Then **Instructor view** → select a learner → **Approve** / **Request changes**. Approving Jordan unlocks Lesson 4 in the learner view.

## What changed from the KSU version
| Item | Spruce version |
|---|---|
| Partner name | Spruce Training |
| Logo | Spruce's own platform logo from sprucetraining.talentlms.com, used exactly as published (`assets/spruce-training-logo.png`) |
| RadonSketch logo | The supplied app icon (`assets/radonsketch-logo.svg`) |
| Brand colour | Penn Blue `#001457` (Spruce's TalentLMS theme colour), with the price-chip blue `#B9D7F4` |
| Font | Mulish on Spruce surfaces (portal, checkout, course banner). The font file is in `assets/fonts` (SIL Open Font License) |
| Portal | `sprucetraining.talentlms.com`, white 72 px header with the logo, TalentLMS navigation (Home · My courses · Catalog · Certificates; instructor: Grading Hub) |
| Courses | 12 real Spruce courses, with their real titles, course codes, prices, CE hours, categories and cover images |
| Featured course | **Spruce-904 ANSI/AARST Mitigation Standard Review** (4 CE hrs, $100, certificate valid 2 years) |
| Ratings | Removed. Spruce doesn't show ratings, so the course code is shown instead |

## Edit before the meeting
All editable content is in the `CONFIG` object at the top of **`app.js`**:
- `partner.name`, `partner.accent`, `partner.logo`, `partner.tagline`, `partner.approval` and `partner.portalDomain`
- `courses`: titles, codes, cover images, prices, credit hours, category, CE badge, and `practice: true` for the orange “Includes RadonSketch practice” tag
- `courseCode`, learner, instructor, readings, compliance checks, bill of materials and the instructor review queue

The accent colour is also the CSS variable `--partner-accent` at the top of `styles.css`. The value in `CONFIG` takes priority.

To rebuild the single shareable file after editing, run:

```bash
python3 build-single-file.py . RadonSketch-Spruce-Partnership-Prototype.html
```

## Notes and assumptions to confirm with Spruce
- Lesson structures are simplified from Spruce's real units. The **Practice Lab** steps are the proposed RadonSketch addition and do not exist in Spruce's courses today.
- The learner, instructor and review-queue names are fictional. No real Spruce instructors, staff or learners are named or pictured. The exam-prep courses that feature real instructors are left out.
- The practice home and its readings are sample data.
- The checkout shows Spruce as the seller and RadonSketch never handling card data. Confirm this commercial model in the agreement.
- Compliance values are simplified for the demo and are not a statement of ANSI/AARST requirements.
- Live-course dates come from Spruce's catalog as of December 2026.
