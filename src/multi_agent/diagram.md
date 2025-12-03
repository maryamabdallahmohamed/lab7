```mermaid
graph TD
    Supervisor -->|route| Researcher
    Researcher -->|result| Supervisor
    Supervisor -->|if done| Writer
    Writer --> End
    Supervisor -->|needs more| Researcher
```
