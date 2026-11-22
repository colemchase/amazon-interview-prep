# Tell Me About a Time You Dove Deep into a Problem

**Leadership Principle:** Dive Deep  
**Use:** [Overhauling EKS with a Hardened Universal Platform Construct](../core-stories/hardened-eks-platform-overhaul.md)

## Draft answer

> I was tasked with building a hardened, universal EKS construct with platform support, but the build and workload environments had different needs and existing functionality that could not be lost. Rather than copy the current implementation, I recreated and improved the system at home. That let me work through the self-bootstrap sequence and understand which capabilities belonged in a shared hardened baseline versus an environment-specific layer.
>
> I used that analysis to deploy the hardened base into the build account, universalize the existing platform chart for operational visibility, and tailor it for Pod Identity. I then added GitHub integration for self-hosted runners through a build-specific wrapper and built a Kargo image and chart promotion pipeline on that cluster. Finally, I created a workload-specific wrapper around the same baseline and migrated the workload clusters.
>
> The result was one hardened EKS foundation rather than divergent environment implementations. The deep work was separating shared platform behavior from build and workload concerns, then validating that the wrappers preserved required functionality while adding new capabilities.

## Skim notes

- Recreate system locally.
- Map bootstrap sequence.
- Separate base, wrappers.
- Universalize platform chart.
- Tailor Pod Identity.
- Add GitHub runners.
- Build Kargo promotion.
- Migrate workload clusters.

## What to emphasize

- Explain why you recreated the system rather than copying the existing implementation.
- Show the design boundary between the shared baseline and environment-specific wrappers.
- Connect the deep technical analysis to a simpler, repeatable platform design.

## Details to confirm

- Bootstrap dependencies.
- Base-wrapper boundary.
- Platform-chart capabilities.
- Pod Identity changes.
- GitHub runner architecture.
- Kargo promotion flow.
- Migration validation.

## Likely follow-ups

- Why recreate locally?
- Why universal construct?
- Why separate wrappers?
- How preserve workloads?
- How validate migrations?
