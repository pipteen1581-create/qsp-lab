---
title: Research
permalink: /research/
layout: page
lead: We build mechanistic models of how drugs, microbes and cells interact — and use them to design better therapies.
# Cards shown on the home page. "anchor" must match the {#...} after each heading below.
themes:
  - title: Phage Therapy
    anchor: phage
    image: research-phage-model.jpg
    summary: Phage–bacteria–immune dynamics, cocktail and antibiotic synergy, and directed evolution of phages.
  - title: Systems Biology of Autophagy
    anchor: autophagy
    image: research-autophagy-abstract.jpg
    summary: The dual role of autophagy in stroke and in cancer resistance to PI3K inhibitors.
  - title: Clinical Pharmacology of Chemotherapeutics
    anchor: chemo
    image: research-chemo.jpg
    summary: Modeling how bacteria and cancer cells grow, adapt and respond to drugs and host immunity.
  - title: Open-Source Modeling Software
    anchor: software
    image: software-tenqsp.jpg
    summary: TenQSP and TenQSP-fit — writing and fitting structured-population PDE models as easily as ODEs.
  - title: Industry Collaboration
    anchor: industry
    image: research-industry.jpg
    summary: Model-informed decisions from biomarker discovery to first-in-human and Phase 2 dose selection.
---

## Phage Therapy {#phage}

<figure class="float"><img src="/img/research-phage-fig3.jpg" alt="Schematic of the phage–bacteria–immune model" loading="lazy"><figcaption>Model of phage–bacteria dynamics, from in vitro single-phage to in vivo cocktail therapy. Figure 3 from <a href="https://doi.org/10.1128/msystems.01384-25">Cha et al., <em>mSystems</em> 2025</a>, CC BY 4.0.</figcaption></figure>

Currently, our primary research interests revolve around unraveling the intricate interplay between bacteria, bacteriophages, and the host's innate immune system. We are particularly focused on understanding the mechanisms underlying phage cocktail synergy, phage-antibiotic synergy, and immunophage synergy.

In a recent study ([Cha et al., *mSystems* 2025](https://doi.org/10.1128/msystems.01384-25)), we built a mechanistic PKPD model of phage therapy against multidrug-resistant *Pseudomonas aeruginosa*, informed by in vitro kinetic assays and in vivo mouse studies. The model showed why selecting phages with low cross-resistance matters for cocktails, and how host immunity shapes the outcome in vivo.

We believe that the major challenges in achieving successful outcomes with phage therapy lie in two key areas: the remarkable specificity of phages and the rapid emergence of phage resistance. The specificity of phages, while advantageous for safety—since phages do not harm human cells or beneficial microbiota—makes it difficult to target a broad spectrum of bacteria with a single phage. 

This specificity necessitates either precise identification of the bacterial target and matching it with the appropriate phage (personalized therapy) or the use of phage cocktails, with or without antibiotics, to empirically target a wide range of unidentified bacteria. While the latter approach is more feasible within current drug development and regulatory frameworks, the true potential of phage therapy lies in its application as a personalized treatment. How to develop and implement phage therapy in a personalized medicine context remains one of the most compelling and ambitious research questions we are determined to answer. This quest drives our ongoing exploration of the evolving landscape of phage therapy, with the goal of creating more targeted, effective, and personalized solutions to combat bacterial infections.

At the drug discovery level, we are deeply interested in leveraging directed evolution to enhance the efficacy of bacteriophages, broaden their bacterial coverage, and overcome phage resistance. By guiding the evolution of phages, we can potentially develop more robust therapies that are better equipped to combat bacterial infections. Mathematical modeling plays a crucial role in this process, providing a powerful tool for designing phage training protocols and predicting the evolutionary trajectories of phage phenotypes. In addition to directed evolution, we are passionate about applying systems biology principles to phage engineering. This integrative approach allows us to map out the complex interactions between phages, bacteria, and the host immune system, leading to more informed strategies for engineering phages with optimized therapeutic properties. Through this work, we aim to contribute to the development of next-generation phage therapies that are more precise, effective, and resistant to bacterial countermeasures.

## Systems Biology of Autophagy {#autophagy}

<figure class="float"><img src="/img/research-autophagy-abstract.jpg" alt="Graphical abstract: Beclin-1 model, experimental validation and simulation results" loading="lazy"><figcaption>The dual role of Beclin-1: model, experimental validation and simulations. Graphical abstract from <a href="https://doi.org/10.1016/j.isci.2025.113270">Cha et al., <em>iScience</em> 2025</a>, CC BY 4.0.</figcaption></figure>

### Stroke

Autophagy plays a dual and complex role in cellular survival, acting both as a mechanism to promote cell health and, under certain conditions, as a trigger for cell death. Our research focuses on modeling the intricate pathways of autophagy to understand this delicate balance and how the modulation of specific proteins involved in the process can influence cell fate. By enhancing or suppressing key proteins, we aim to explore how these interventions affect cellular survival and death in various disease contexts.

One particular focus of our research is the interplay between autophagy and apoptosis in stroke, where both processes are known to occur simultaneously. Despite ongoing efforts to achieve neuroprotection by modulating autophagy, therapeutic success has remained elusive. The primary challenge lies in the context-dependent effects of autophagy: what is protective under one condition may become harmful under another. Through a combination of mathematical modeling and laboratory experiments, we have centered our attention on Beclin-1, a key protein upregulated during stroke.

Our findings ([Cha et al., *iScience* 2025](https://doi.org/10.1016/j.isci.2025.113270)) reveal that the effect of Beclin-1-induced autophagy is highly dependent on the level of ischemic stress. Under mild stress conditions, autophagy is largely cytoprotective, aiding in cell survival. However, under severe ischemic stress, Beclin-1-driven autophagy shifts towards a cytotoxic role, contributing to cell death. This discovery suggests the existence of a "cytoprotective window" for Beclin-1 expression, within which autophagy promotes cell survival. This window is influenced by various factors, including the severity of stress and other cellular conditions.

By quantitatively mapping the relationship between stress levels and Beclin-1 expression, our work has proposed downregulation of Beclin-1 under severe ischemic stress as a potential neuroprotective strategy. Our simulations suggest that inhibiting Beclin-1 could extend the "Golden Hour" for thrombolytic therapy, offering a wider therapeutic window and enhancing treatment outcomes in stroke.

### Autophagy-mediated cancer cell resistance to PI3K inhibitors

The PI3K signaling pathway is critical in many cancers, and its inhibition can induce autophagy as a compensatory survival mechanism. Hence, upregulation of autophagy in cancer cells can render them resistant to PI3K inhibitors. Our earlier work showed that combining a PI3K inhibitor with an autophagy inhibitor achieved synergistic cancer cell killing ([Kim et al., *Biomed Pharmacother* 2025](https://doi.org/10.1016/j.biopha.2025.118620)). Based on this finding, we are working to understand the biological mechanisms by which this synergy is achieved. To this end, we are developing QSP models to explore the interaction between PI3K inhibitors and autophagy, aiming to identify optimal strategies that enhance therapeutic efficacy while mitigating resistance.

## Clinical Pharmacology of Chemotherapeutic Agents {#chemo}

<figure class="float"><img src="/img/research-chemo.jpg" alt="Simulated target-cell counts under repeated dosing, with resistant cells taking over" loading="lazy"><figcaption>Illustrative simulation: repeated dosing kills susceptible cells, but a resistant subpopulation regrows.</figcaption></figure>

Chemotherapeutic agents, which include antibacterial and anticancer drugs, share a similar pharmacologic mode of action (i.e., killing the target cells). From a modeling perspective, both require models of target cell growth and turnover, the killing effect, drug pharmacokinetics, and host immune dynamics. Our group is interested in modeling how bacteria or cancer cells grow, adapt, and evolve within the human environment, how drugs reach the site of action and act on the target cells, and how host immunity modulates both the target cells and the drugs.

## Open-Source Modeling Software {#software}

<figure class="float"><img src="/img/software-tenqsp.jpg" alt="Heatmap of population density over age and time showing successive generations" loading="lazy"><figcaption>Successive generations of an age-structured population (McKendrick–von Foerster), simulated with TenQSP.</figcaption></figure>

Many pharmacometric and QSP models contain quantities distributed over an attribute — time since an event, tissue position or phenotype — rather than held in a well-mixed compartment. Because established population-modeling software does not solve partial differential equations, such structure is usually approximated by transit-compartment chains, which hides it in the choice of how many compartments to use. For example, a chain of N transit compartments is exactly a first-order discretization of transport, so N silently fixes the dispersion of the delay.

To remove this constraint, we develop open-source tools that make PDEs as easy to write as ODEs:

- **[TenQSP](/software/#tenqsp)** — write models directly as structured-population PDEs, with verified numerics, mass-balance tracking and exact gradients.
- **[TenQSP-fit](/software/#tenqsp-fit)** — fit TenQSP models to NONMEM-formatted data by optimization, FOCE-I or NUTS, with diagnostics of what the data can and cannot determine.

See the [Software](/software/) page and our [bioRxiv preprint](https://doi.org/10.64898/2026.11.25.769345).

## Industry Collaboration {#industry}

<figure class="float"><img src="/img/research-industry.jpg" alt="Simulated concentration–time profiles with 90% prediction intervals for three dose levels" loading="lazy"><figcaption>Illustrative population PK simulation: median and 90% prediction interval at three dose levels against a target range.</figcaption></figure>

As an applied discipline, clinical pharmacology delivers its greatest value when integrated into the drug development process. While basic research drives the discovery of novel drug targets and compounds, a thorough understanding of the PK/PD properties of lead candidates—and the ability to optimize dosing regimens—is essential for success in both preclinical and clinical development phases.

Our team has collaborated with multiple pharmaceutical and biotechnology companies to support key decision-making processes, including:

1. Biomarker discovery through machine learning approaches
2. Determination of the first-in-human (FIH) dose
3. Dose-response analysis based on Phase 1 clinical trial data
4. Model-informed derivation of the recommended Phase 2 dose (RP2D)
