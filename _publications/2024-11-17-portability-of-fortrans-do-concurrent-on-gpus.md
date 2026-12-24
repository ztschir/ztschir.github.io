---
title: "Portability of Fortran's do concurrent on GPUs"
type: paper
permalink: /publication/2024-11-17-portability-of-fortrans-do-concurrent-on-gpus
date: 2024-11-17
last_modified_at: 2026-12-23
description: >-
  SC24 workshop paper on the portability of Fortran's do concurrent loops across
  GPU vendors, tested with the HipFT solar surface flux code.
authors:
  - R. M. Caplan
  - M. M. Stulajter
  - J. A. Linker
  - J. Larkin
  - H. A. Gabb
  - S. Su
  - I. Rodriguez
  - Z. Tschirhart
  - N. Malaya
citation_authors:
  - Caplan, Ronald M.
  - Stulajter, Miko M.
  - Linker, Jon A.
  - Larkin, Jeff
  - Gabb, Henry A.
  - Su, Shiquan
  - Rodriguez, Ivan
  - Tschirhart, Zachary
  - Malaya, Nicholas
venue: "SC24-W: Workshops of the International Conference for High Performance Computing, Networking, Storage and Analysis"
venue_short: SC24 Workshops, WACCPD
publisher: IEEE
pages: 1904-1913
doi: 10.1109/SCW63240.2024.00240
links:
  - label: arXiv preprint
    url: https://arxiv.org/abs/2408.07843
citation: >-
  R. M. Caplan, M. M. Stulajter, J. A. Linker, J. Larkin, H. A. Gabb, S. Su,
  I. Rodriguez, Z. Tschirhart, and N. Malaya, "Portability of Fortran's 'do
  concurrent' on GPUs," in SC24-W: Workshops of the International Conference for
  High Performance Computing, Networking, Storage and Analysis, IEEE, 2024,
  pp. 1904-1913, doi: 10.1109/SCW63240.2024.00240.
abstract:
  - >-
    There is a continuing interest in using standard language constructs for
    accelerated computing in order to avoid (sometimes vendor-specific) external
    APIs. For Fortran codes, the do concurrent (DC) loop has been successfully
    demonstrated on the NVIDIA platform. However, support for DC on other
    platforms has taken longer to implement. Recently, Intel has added DC GPU
    offload support to its compiler, as has HPE for AMD GPUs. In this paper, we
    explore the current portability of using DC across GPU vendors using the
    in-production solar surface flux evolution code, HipFT. We discuss
    implementation and compilation details, including when/where using
    directive APIs for data movement is needed/desired compared to using a
    unified memory system. The performance achieved on both data center and
    consumer platforms is shown.
---
