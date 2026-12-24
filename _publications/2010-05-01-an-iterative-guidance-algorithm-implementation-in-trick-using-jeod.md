---
title: "Iterative Targeting Algorithm in the Monte Carlo Framework"
type: report
permalink: /publication/2010-05-01-an-iterative-guidance-algorithm-implementation-in-trick-using-jeod
date: 2010-05-01
last_modified_at: 2026-12-23
description: >-
  UT Austin and NASA JSC report on an iterative spacecraft targeting algorithm
  built in NASA's Trick simulation framework.
venue: UT/JSC Trick Modeling Initiative, The University of Texas at Austin and NASA Johnson Space Center
venue_short: UT Austin and NASA JSC, 2010
team_note: Undergraduate research team report. I was one of the two team leads.
pdf: /files/TrickIterativeTargetingAlgorithmInTheMonteCarloFrameworkReport.pdf
pdf_label: Report PDF
links:
  - label: PowerPoint slides
    url: /files/TrickIterativeTargetingAlgorithmInTheMonteCarloFrameworkPresentation.pptx
abstract:
  - >-
    The present study focuses on the implementation of an iterative targeting
    algorithm within a Trick simulation environment. A team of undergraduate
    research students at The University of Texas at Austin accomplished the
    investigation and software implementation. The simulation developed seeks
    to identify the impulsive maneuver required by a spacecraft to transfer
    between two arbitrary points in Earth orbit. The initial state and the
    terminal position vector are inputs to the Trick simulation. Then, Trick's
    built-in Monte Carlo master/slave framework is used to converge on the
    impulsive maneuver required for the spacecraft to initiate the transfer.
    The spacecraft trajectory modeling is accomplished through Trick with
    simple, two-body, point mass equations of motion.
  - >-
    The targeting algorithm relies on the availability of the state transition
    matrix (STM). To facilitate a generalized force model and future JSC
    Engineering Orbital Dynamics (JEOD) implementation, the STM is constructed
    with a finite differencing algorithm. Thus, the Trick simulation developed
    in this report is divided into three routines: the physical simulation, the
    finite differencing process, and the targeting process.
  - >-
    The physical simulation consists of a set of differential equations
    integrated with Trick. The finite differencing process calculates the STM.
    Finally, the targeting process employs the STM to identify the necessary
    changes in the initial state to achieve the desired end state. This work
    builds on the results of a previous study of optimization in Trick and the
    Cannonball tutorial provided with the Trick documentation.
---
