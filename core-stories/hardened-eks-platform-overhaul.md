# Overhauling EKS with a Hardened Universal Platform Construct

## Leadership Principles demonstrated

- [Invent and Simplify](../leadership-principles/invent-and-simplify.md) — primary
- [Ownership](../leadership-principles/ownership.md)
- [Insist on the Highest Standards](../leadership-principles/insist-on-the-highest-standards.md)
- [Deliver Results](../leadership-principles/deliver-results.md)

## STAR story

### Situation

I was tasked with implementing a hardened, universal EKS construct with platform support. The existing environment had separate build and workload-account needs, and the platform capabilities already used by workload accounts needed to become available in the build environment without losing workload functionality.

### Task

Create a reusable hardened EKS foundation, support the distinct needs of build and workload clusters through clear wrappers, and migrate the workload clusters onto the improved design.

### Action

While recreating and improving the system at home, I developed a self-bootstrapping EKS cluster construct. I used that sequencing as the foundation for the EKS construct in my current project.

I first deployed the hardened base construct into the build account. I then universalized the platform chart already used in workload accounts so it could run in the build cluster and provide operational visibility. I preserved the functionality needed by workloads while tailoring the chart for Pod Identity.

Next, I connected GitHub integration so the build cluster could run self-hosted runners. I did this by wrapping the hardened baseline construct with a build-specific wrapper rather than creating a separate cluster design.

On the hardened build cluster, I implemented a Kargo-based image and chart promotion pipeline. Finally, I wrapped the same hardened baseline with a workload-specific wrapper and migrated the workload EKS clusters onto that construct.

### Result

The project moved from separate, environment-specific cluster implementations to a hardened universal EKS foundation with targeted build and workload wrappers. The build cluster gained platform visibility, Pod Identity support, self-hosted GitHub runners, and a Kargo-based promotion pipeline. The workload clusters were migrated to the hardened construct while retaining their required functionality.

## Why this story fits

- **Invent and Simplify:** I replaced divergent cluster implementations with one reusable hardened foundation and targeted wrappers.
- **Ownership:** I built and validated the self-bootstrapping sequence, then carried the design from foundation through pipeline implementation and workload migration.
- **Insist on the Highest Standards:** The work started with a hardened EKS baseline and preserved workload functionality while adding consistent platform capabilities.
- **Deliver Results:** I delivered the build platform capabilities and migrated the workload clusters to the new construct.

## Details to add before the interview

- Hardening requirements.
- Self-bootstrap sequence.
- Build-account scope.
- Platform-chart capabilities.
- Pod Identity changes.
- GitHub runner design.
- Kargo promotion flow.
- Workload migration count.
- Migration safety evidence.

## Likely follow-ups

- Why universal construct?
- Why separate wrappers?
- Why bootstrap first?
- How preserve workloads?
- How validate migrations?
- What would improve?
