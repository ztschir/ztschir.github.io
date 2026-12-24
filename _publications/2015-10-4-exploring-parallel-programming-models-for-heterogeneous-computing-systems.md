---
title: "Exploring Parallel Programming Models for Heterogeneous Computing Systems"
type: paper
permalink: /publication/2015-10-4-exploring-parallel-programming-models-for-heterogeneous-computing-systems
date: 2015-10-04
last_modified_at: 2026-12-23
description: >-
  IEEE IISWC 2015 paper comparing C++ AMP and OpenACC with OpenCL for
  performance and productivity on CPU-GPU systems and APUs.
authors:
  - M. Daga
  - Z. S. Tschirhart
  - C. Freitag
citation_authors:
  - Daga, Mayank
  - Tschirhart, Zachary S.
  - Freitag, Chip
venue: 2015 IEEE International Symposium on Workload Characterization (IISWC)
venue_short: IEEE IISWC 2015
publisher: IEEE
doi: 10.1109/IISWC.2015.16
pdf: /files/ExploringParallelProgrammingModelsForHeterogeneousComputingSystems.pdf
pdf_label: Preprint PDF
citation: >-
  M. Daga, Z. S. Tschirhart, and C. Freitag, "Exploring Parallel Programming
  Models for Heterogeneous Computing Systems," in 2015 IEEE International
  Symposium on Workload Characterization (IISWC), IEEE, 2015,
  doi: 10.1109/IISWC.2015.16.
abstract:
  - >-
    Parallel systems that employ CPUs and GPUs as two heterogeneous
    computational units have become immensely popular due to their ability to
    maximize performance under restrictive thermal budgets. However, programming
    heterogeneous systems via traditional programming models like OpenCL or CUDA
    involves rewriting large portions of application-code. They also lead to
    code that is not performance portable across different architectures or
    even across different generations of the same architecture. In this paper,
    we evaluate the current state of two emerging parallel programming models:
    C++ AMP and OpenACC. These emerging programming paradigms require minimal
    code changes and rely on compilers to interact with the low-level hardware
    language, thereby producing performance portable code from an application
    standpoint. We analyze the performance and productivity of the emerging
    programming models and compare them with OpenCL using a diverse set of
    applications on two different architectures, a CPU coupled with a discrete
    GPU and an Accelerated Programming Unit (APU). Our experiments demonstrate
    that while the emerging programming models improve programmer productivity,
    they do not yet expose enough flexibility to extract maximum performance as
    compared to traditional programming models.
---
