# Atlas Architecture

```text
                    ┌─────────────────────┐
                    │      AWS Account    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Boto3 Discovery   │
                    │      Engine         │
                    └──────────┬──────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼

┌─────────────┐      ┌────────────────┐     ┌────────────────┐
│ VPC Parser  │      │ EC2 Discovery  │     │ Security Group │
└──────┬──────┘      └───────┬────────┘     │   Analysis     │
       │                     │              └───────┬────────┘
       │                     │                      │
       └─────────────┬───────┴──────────────┬───────┘
                     │                      │
                     ▼                      ▼

          ┌──────────────────────────────┐
          │     Relationship Engine      │
          │                              │
          │  VPC → Subnet                │
          │  VPC → Route Table           │
          │  VPC → Security Group        │
          │  Subnet → EC2                │
          └──────────────┬───────────────┘
                         │
                         ▼

          ┌──────────────────────────────┐
          │      Risk Detection Engine   │
          │                              │
          │  Open Security Groups        │
          │  Public Exposure Detection   │
          └──────────────┬───────────────┘
                         │
                         ▼

          ┌──────────────────────────────┐
          │      Graph Builder           │
          │                              │
          │  nodes[]                     │
          │  relationships[]             │
          └──────────────┬───────────────┘
                         │
                         ▼

          ┌──────────────────────────────┐
          │      data.json Export        │
          └──────────────┬───────────────┘
                         │
                         ▼

          ┌──────────────────────────────┐
          │      Atlas Frontend          │
          │                              │
          │ Infrastructure Dashboard     │
          │ Risk Visualization           │
          │ Interactive Graph            │
          └──────────────────────────────┘
```