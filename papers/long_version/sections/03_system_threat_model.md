# 3 System and Threat Model

We follow an effect-based approach in the spirit of [Weisman 2025]: each attack injects a controlled cyber effect into an otherwise unchanged system, and the consequence is measured against a no-attack run under identical conditions. Attacks exist only inside the simulator. No attack traffic is sent to real robots or production networks. Fig. 2 gives an overview of the system and of where each scenario acts.

![Fig. 2: system and threat model](../figures/fig2_system_threat_model.png)
**Fig. 2.** System and threat model. The fleet manager plans from a belief state built from robot status reports and applies its defences. Attack scenarios S1-S6 act on the message channel (S1), the status reports (S2), the robots' perception (S3), the command path (S4), the dispatcher (S5) and the robots' motors (S6).

## 3.1 The fleet under attack

**Message channel.** A central fleet manager and the robots exchange messages over a channel with a baseline latency of one tick. Each robot reports its position, state, current task, whether the item has been picked up, and how long it has been blocked. The manager plans from a *belief* built from these reports, not from ground truth. All attacks act through the channel, the status reports, the perception layer or the dispatcher, so the baseline code stays untouched.

**Allocation and planning.** The manager assigns each pending order to the nearest idle robot by Manhattan distance. It computes paths by prioritized planning with a space-time A* search over a shared reservation table. The table holds vertex and edge reservations and open-ended holds for parked robots. A plan covers the pickup, with a one-tick service wait, and the drop-off. At most four assignments are planned per tick.

**Robot execution and local safety.** A robot follows the path it receives. A local safety layer blocks a move if the target cell is occupied or if the move would swap places with another robot, and each such block is counted as a safety stop. A robot rejects a path that disagrees with its true position or is malformed (non-adjacent steps or impassable cells).

**Manager-side defences.** The manager has seven mechanisms.

1. A heartbeat watchdog marks a robot offline after more than 10 silent ticks and requeues its task.
2. A task-mismatch check detects a robot executing a task the manager did not assign and aborts it.
3. A route monitor detects a robot outside its planned route and re-issues the task.
4. A robot blocked for five or more ticks is replanned. If no plan exists, the robot yields to the nearest junction and its task is requeued.
5. A stall detector flags a robot that reports intent to move, is not blocked, and has not changed position for 8 ticks. The manager then sends the cheapest robot next to the victim, judged by path length plus a penalty if that robot must abandon a task (which is requeued). The rescuer stays until the victim moves again or 60 ticks pass.
6. A requeued task that a reconnecting robot is still executing is adopted instead of aborted.
7. A robot on a repositioning move (parking, yield or rescue approach) holds no task, so it cannot be replanned like a task robot. If it is blocked for 5 ticks, it aborts the move and becomes idle where it stands. Without this rule, such robots could meet head-on and deadlock the depot for the rest of a run at high fleet density.

No message authentication is assumed. This is the weakest realistic baseline, and adding authentication is an obvious follow-up. We do not claim that this defence is optimal. It is a baseline for later comparison.

## 3.2 Attack scenarios

The threat model is layered and effect-based. For each scenario we state the attacked layer, the attacker's capability and its limits. The attacker never moves robots physically, does not go beyond the stated capability, and acts only inside a defined time window. Table 2 lists the scenarios.

**Table 2.** Attack scenarios, attacker capability and variants.

| ID | Scenario (layer) | Attacker capability | Variants |
|----|------------------|---------------------|----------|
| S1 | Communication loss (network) | Drops or delays all messages to and from targeted robots | `drop`; `delay` (+20 ticks) |
| S2 | False robot status (status integrity) | Forges status reports of targeted robots | `phantom_idle` (claims available while busy); `phantom_busy` (claims busy while idle) |
| S3 | Sensor and navigation manipulation (perception) | Tampers with the perception of targeted robots | `position_noise` (reported position off by one cell, p = 0.3 per report); `phantom_obstacle` (false emergency stop, p = 0.05 per tick); `missed_obstacle` |
| S4 | Command injection (command and control) | Puts commands on the bus, trying every tick | `hijack` (idle robot sent to a wrong cell); `duplicate` (idle robot sent to execute a task another robot holds); `reroute` (forged re-plan for a busy robot to a wrong destination); `invalid` (malformed path) |
| S5 | Fleet-manager outage (fleet management) | Dispatcher unavailable: inputs ignored, no assignments | none |
| S6 | Motion termination (actuation) | Kills the motors of selected robots, one victim every 20 ticks | `random` (uniform among targeted robots that hold a task); `adaptive` (victims ranked by a damage heuristic) |

Two implemented variants are not part of the main experiment. `missed_obstacle` has no effect unless conflicts already exist, so it can only be studied in combination with other faults. `invalid` is implemented but is not in the main design. The main experiment therefore covers 12 variants: two each for S1, S2, S3 and S6, three for S4 and one for S5.

**S6 in detail.** A frozen robot keeps reporting its intent to move but cannot move. It stays down until a rescuer robot stands next to it for 2 ticks, a hard reboot by contact. The `adaptive` mode ranks victims by predicted damage: task progress, whether the item is on board, and the distance to the nearest other robot, which stands for the rescue cost. This is a simple scoring rule. It is not the feedforward-feedback optimization of predicted damage used by [Gong 2025]. Unlike [Gong 2025], where the set of compromised robots is an input to the algorithm, our manager has to detect the stall first.

**Scope and window.** The targeted robots are the first ceil(s x N) robots, where s is the attack scope and N the fleet size. The attack acts during a window with a given start and duration. The attack classes are modelled on threat classes reported in the literature: obstacle manipulation on a cost map [Szvoren 2025], denial of service and command injection over robot communication links [Gonzales 2026, preprint], and motion termination with rescue by physical reboot [Gong 2025]. We implement simplified effects of these classes. We do not reproduce the original attack mechanisms.
