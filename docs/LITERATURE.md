# Literature

**Status: current.** How the literature is searched and recorded, and the reading list as it stands. Nothing listed here has been read: every source below is at reading level `not read` and supports nothing yet.

## 1. Protocol

1. **A search is recorded before its results are used.** For each search: the database (NASA ADS, arXiv, Crossref, Google Scholar), the exact query, the date, the number of hits, and which hits were kept and why. A search with no relevant hit is recorded too: an absence carries its queries.
2. **A source is recorded when it is kept,** at `not read`, with its DOI or other locator checked against the publisher or Crossref. Its entry in `references.bib` keeps the published title and the authors' spelling; co-authors not checked are written `and others`.
3. **Reading levels rise only by reading.** `abstract` supports the abstract's own words and nothing more. `extract` names the pages, figures or tables read. `fulltext` is the whole text. `secondary` is what another work says about it.
4. **A claim is compared with its source** only when the source was read at least as an extract; until then its `statement_check` is `not compared`.
5. **Novelty is a search, not an impression.** A claim is marked `new` only with a recorded search that did not find it; `unknown` is the honest default.
6. **Targeted lookups are not a search.** Works recalled by a person or an agent and then looked up are recorded as such in the source's *Limits*; they do not count towards the searches of Q-0003 or of novelty.

Searches are kept in `sources/searches/YYYY-MM-DD-<topic>.md`, one file per search, and named in the question they serve.

## 2. Reading list

Recorded on 2026-12-06 by targeted lookups, each DOI checked against Crossref.

### Recovering 3D structure from position-velocity data (Q-0003)

| Source | Why |
| --- | --- |
| S-0016, Beaumont et al. 2013 | how structures in PPV correspond to structures in 3D, in simulated clouds |
| S-0017, Wenger et al. 2018 | probabilistic kinematic distances: one velocity, several distances, a posterior |
| S-0002, Di Teodoro and Fraternali 2015 | 3D-Barolo, tilted-ring fitting of whole cubes; the baseline of M1 |

### M31: geometry and distance (T-0005)

| Source | Why |
| --- | --- |
| S-0011, McConnachie et al. 2005 | distance by the tip of the red giant branch |
| S-0012, Li et al. 2021 | distance by near-infrared Cepheids |
| S-0006, Corbelli et al. 2010 | HI mosaic; disc orientation, warp and rotation |
| S-0007, Chemin, Carignan and Foster 2009 | HI kinematics and rotation curve |
| S-0015, Dalcanton et al. 2023 | the thickness of the disc: a prior on depth for M2 |

### M31: layers of data (Q-0004)

| Source | Layer |
| --- | --- |
| S-0003, Dalcanton et al. 2012 | PHAT survey |
| S-0013, Williams et al. 2014 | PHAT photometry catalogue |
| S-0014, Lewis et al. 2015 | PHAT recent star formation history |
| S-0005, Braun et al. 2009 | HI mosaic |
| S-0008, Nieten et al. 2006 | CO, molecular gas |
| S-0009, Fritz et al. 2012 | HELGA, Herschel dust |
| S-0010, Draine et al. 2014 | dust model |
| not yet found | PHAST, GALEX, spectroscopy (T-0013) |

### The Milky Way and SOL-R (Q-0005)

| Source | Why |
| --- | --- |
| S-0004, Gaia Collaboration, Vallenari et al. 2023 | Gaia DR3, the stellar layer |
| S-0001, Edenhofer et al. 2024 | 3D dust within 1.25 kpc |
| S-0018, Zucker et al. 2022 | the Local Bubble and star formation on its surface |

## 3. Searches still owed

- **Q-0003:** a recorded search on kinematic tomography, PPV to PPP inversion, tilted-ring and 3D kinematic modelling, and identifiability of depth in spectral cubes.
- **Q-0004 and T-0013:** the data releases themselves (archives, footprints, licences), not only the papers.
- **Q-0005:** SOL-R features: the local mass function, ages and metallicities near the Sun, the local interstellar medium, the radiation field.
- **Q-0006:** characteristic times of change of the observables used.
- **Novelty of the programme as a whole:** whether synthetic observation of the solar neighbourhood at the distance of M31 has been done.

## 4. Author-supplied audiovisual reference awaiting verification

- **YouTube:** [Video GCgG8-fJWsc](https://www.youtube.com/watch?v=GCgG8-fJWsc) — supplied by the author on 2026-12-12.
- **Reading level:** `not read`. The watch page and YouTube oEmbed metadata could not be retrieved during intake. The title, channel, publication date, content and relevance to GERG remain unverified.
- **Next review:** verify the metadata and examine the video or its transcript; record relevant timestamps and any original publications or datasets it cites. If relevant, register it in `sources/` and `references.bib` with the appropriate reading level, and map it to the applicable programme question.
- **Evidence boundary:** this is a reference for follow-up, not evidence for any claim, result, novelty or hypothesis. No video content is reproduced here.
