/**
 * AI Practical Laboratory - Interactive UI Controllers for All 12 Practicals
 * Provides interactive animations, SVG graphics, canvas rendering, and API communication.
 */

window.REAL_LIFE_SCENES = {
    1: { icon: "fa-robot", title: "Animated Cleaning Robot", subtitle: "Sense → Think → Act → Clean in a smart hotel room" },
    2: { icon: "fa-truck", title: "AI Delivery Route Planner", subtitle: "Real city roads · BFS / DFS / UCS · DLS water tank" },
    3: { icon: "fa-hospital", title: "AI Hospital Path Planner", subtitle: "A* delivers urgent medicine Pharmacy → Emergency" },
    4: { icon: "fa-gamepad", title: "AI Game Arena", subtitle: "Tic-Tac-Toe · Connect Four · Nim vs Minimax / Alpha-Beta" },
    5: { icon: "fa-balance-scale", title: "AI Decision Arena", subtitle: "Loan · Traffic · Machine Maintenance expert systems" },
    6: { icon: "fa-calendar-alt", title: "AI Exam Timetable Generator", subtitle: "CSP + Backtracking + Consistency Checking" },
    7: { icon: "fa-heartbeat", title: "AI Health Risk Analyzer", subtitle: "Bayesian Network probabilistic inference" },
    8: { icon: "fa-headset", title: "AI IT Helpdesk Analyzer", subtitle: "NLP classifies tickets · priority · explainability" },
    9: { icon: "fa-robot", title: "AI Warehouse Robot Planner", subtitle: "STRIPS + Goal-Stack · generate & execute on a grid" },
    10: { icon: "fa-satellite", title: "Rover Grid Navigation", subtitle: "Value iteration learns safe policies" },
    11: { icon: "fa-user-graduate", title: "Course Prerequisite Proof", subtitle: "Logic inference verifies eligibility" },
    12: { icon: "fa-chart-line", title: "Student Success Early Warning", subtitle: "ML models predict outcomes from habits" }
};

window.UIHelpers = {
    setLoading(container, message = "Running algorithm...") {
        if (!container) return;
        container.innerHTML = `
            <div class="p-4 text-center text-muted">
                <div class="spinner-border text-primary mb-2" role="status" style="width:2.5rem; height:2.5rem;">
                    <span class="visually-hidden">Loading...</span>
                </div>
                <div class="fw-semibold mt-2">${message}</div>
            </div>`;
    },
    sceneBanner(id, chips = []) {
        const s = window.REAL_LIFE_SCENES[id] || { icon: "fa-brain", title: "Real-Life Demo", subtitle: "" };
        const chipHtml = chips.map((c, i) => `
            <div class="scene-chip" style="animation-delay:${i * 0.08}s">
                <div class="chip-icon"><i class="fas ${c.icon || "fa-circle"}"></i></div>
                <div class="chip-val">${c.val}</div>
                <div class="chip-lbl">${c.lbl}</div>
            </div>`).join("");
        return `
            <div class="scene-stage anim-fade-up">
                <div class="scene-title"><i class="fas ${s.icon} me-2"></i>${s.title}</div>
                <div class="scene-sub">${s.subtitle}</div>
                <div class="scene-visual">${chipHtml}</div>
            </div>`;
    },
    setOutput(container, html) {
        if (!container) return;
        container.innerHTML = `<div class="anim-fade-up">${html}</div>`;
        try {
            container.scrollIntoView({ behavior: "smooth", block: "nearest" });
        } catch (_) { /* ignore */ }
    },
    staggerRows(selector) {
        document.querySelectorAll(selector).forEach((el, i) => {
            el.classList.add("anim-step");
            el.style.animationDelay = `${i * 0.05}s`;
        });
    }
};

window.PracticalRunner = {
    currentPracticalId: null,

    init(practicalId) {
        this.currentPracticalId = practicalId;
        const fn = this[`initPractical_${practicalId}`];
        if (typeof fn === "function") {
            fn.call(this);
        }

        // Auto-run if query param ?autorun=1 exists
        const urlParams = new URLSearchParams(window.location.search);
        if (urlParams.get("autorun") === "1") {
            setTimeout(() => {
                const runBtn = document.getElementById("btnRunPractical");
                if (runBtn) runBtn.click();
            }, 300);
        }
    },

    // ==========================================================================
    // PRACTICAL 1: ANIMATED CLEANING ROBOT (Sense → Think → Act → Clean)
    // ==========================================================================
    initPractical_1() {
        const agentTypeEl = document.getElementById("p1_agent_type");
        const tempEl = document.getElementById("p1_temp");
        const tempValEl = document.getElementById("p1_temp_val");
        const targetTempEl = document.getElementById("p1_target_temp");
        const dirtyEl = document.getElementById("p1_dirty");
        let animTimer = null;

        if (tempEl && tempValEl) {
            tempEl.addEventListener("input", () => {
                tempValEl.textContent = `${tempEl.value}°C`;
            });
        }

        window.runP1 = async () => {
            const res = await fetch("/api/practical/1/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    agent_type: agentTypeEl.value,
                    temperature: parseFloat(tempEl.value),
                    target_temp: parseFloat(targetTempEl.value),
                    is_dirty: dirtyEl.checked
                })
            });
            const data = await res.json();
            playRobotAnimation(data);
        };

        window.loadExampleP1 = () => {
            agentTypeEl.value = "goal";
            tempEl.value = 29.0;
            if (tempValEl) tempValEl.textContent = "29.0°C";
            targetTempEl.value = 22.0;
            dirtyEl.checked = true;
            window.runP1();
        };

        window.resetP1 = () => {
            if (animTimer) clearInterval(animTimer);
            agentTypeEl.value = "reflex";
            tempEl.value = 25.0;
            if (tempValEl) tempValEl.textContent = "25.0°C";
            targetTempEl.value = 22.0;
            dirtyEl.checked = false;
            document.getElementById("p1_output_container").innerHTML =
                `<div class="output-empty"><i class="fas fa-robot fa-2x mb-2 d-block" style="color:var(--teal)"></i>Click <b>Run Algorithm</b> to watch the robot Sense → Think → Clean.</div>`;
        };

        function robotStageHtml(frame, agentType) {
            const tempPct = Math.min(100, Math.max(8, ((frame.temperature - 15) / 20) * 100));
            const dust = frame.dust_level ?? (frame.is_dirty ? 80 : 0);
            const phase = frame.robot_phase || frame.phase || "idle";
            const bubble = frame.thought || frame.action || "Ready";
            return `
                <div class="robot-stage">
                    <div class="process-pipeline">
                        ${["sense","think","act"].map(p => `
                            <div class="process-step ${frame.phase === p || (p==="act" && frame.phase==="act") ? "active" : ""}">
                                ${p === "sense" ? "1. SENSE" : p === "think" ? "2. THINK" : "3. ACT / CLEAN"}
                            </div>`).join('<span class="process-arrow">→</span>')}
                    </div>
                    <div class="room-visual robot-room">
                        <div class="dust-layer" style="opacity:${Math.min(0.75, dust / 100)}"></div>
                        <div class="room-thermometer"><div class="fill" style="height:${tempPct}%"></div></div>
                        <div class="ac-unit ${frame.ac_on ? "active" : ""}"><i class="fas fa-wind me-1"></i>AC ${frame.ac_on ? "ON" : "OFF"}</div>
                        <div class="thought-bubble ${phase === "thinking" || frame.phase === "think" ? "show" : ""}">
                            <i class="fas fa-brain me-1"></i>${bubble}
                        </div>
                        <div class="anim-robot ${phase}" style="left:${frame.robot_x || 15}%">
                            <div class="robot-body"><i class="fas fa-robot"></i></div>
                            <div class="robot-status">${(frame.label || phase).toUpperCase()}</div>
                        </div>
                        <div class="floor-label">Smart Hotel Room · ${agentType} agent</div>
                    </div>
                    <div class="row g-2 mt-2">
                        <div class="col-3"><div class="stats-badge"><div class="stats-badge-val">${frame.temperature}°C</div><div class="stats-badge-lbl">Temp</div></div></div>
                        <div class="col-3"><div class="stats-badge"><div class="stats-badge-val">${dust}%</div><div class="stats-badge-lbl">Dust</div></div></div>
                        <div class="col-3"><div class="stats-badge"><div class="stats-badge-val">${frame.is_dirty ? "Dirty" : "Clean"}</div><div class="stats-badge-lbl">Floor</div></div></div>
                        <div class="col-3"><div class="stats-badge"><div class="stats-badge-val">${frame.action || "—"}</div><div class="stats-badge-lbl">Action</div></div></div>
                    </div>
                </div>`;
        }

        function playRobotAnimation(data) {
            const container = document.getElementById("p1_output_container");
            const frames = data.animation_frames || [];
            if (!frames.length) {
                UIHelpers.setOutput(container, "<div class='text-danger'>No animation frames returned.</div>");
                return;
            }
            if (animTimer) clearInterval(animTimer);
            let i = 0;
            const paint = () => {
                const frame = frames[i];
                let html = UIHelpers.sceneBanner(1, [
                    { icon: "fa-robot", val: data.agent_type, lbl: "Agent" },
                    { icon: "fa-thermometer-half", val: data.final_state.temperature + "°C", lbl: "Final Temp" },
                    { icon: "fa-broom", val: data.final_state.is_dirty ? "Dirty" : "Clean", lbl: "Floor" },
                    { icon: "fa-shoe-prints", val: data.total_steps, lbl: "Cycles" }
                ]);
                html += robotStageHtml(frame, data.agent_type);
                if (i === frames.length - 1) {
                    html += `<div class="table-responsive mt-3"><table class="table table-bordered table-custom">
                        <thead><tr><th>Step</th><th>Temp</th><th>Dust</th><th>Action</th><th>Robot Thought</th><th>Goal</th></tr></thead><tbody>`;
                    data.steps.forEach((st, idx) => {
                        html += `<tr class="anim-step" style="animation-delay:${idx * 0.05}s">
                            <td><b>#${st.step}</b></td><td>${st.temperature}°C</td>
                            <td>${st.dust_level ?? "—"}%</td>
                            <td><span class="badge bg-primary">${st.action}</span></td>
                            <td><small>${st.thought || st.reason}</small></td>
                            <td>${st.goal_reached ? '<span class="badge bg-success">Done</span>' : '<span class="badge bg-secondary">Working</span>'}</td>
                        </tr>`;
                    });
                    html += `</tbody></table></div>`;
                }
                UIHelpers.setOutput(container, html);
            };
            paint();
            animTimer = setInterval(() => {
                i += 1;
                if (i >= frames.length) {
                    clearInterval(animTimer);
                    animTimer = null;
                    return;
                }
                paint();
            }, 900);
        }
    },

    // ==========================================================================
    // PRACTICAL 2: AI DELIVERY ROUTE PLANNER + DLS WATER TANK
    // ==========================================================================
    initPractical_2() {
        const startEl = document.getElementById("p2_start");
        const goalEl = document.getElementById("p2_goal");

        function selectedAlgo() {
            const el = document.querySelector('input[name="p2_algo"]:checked');
            return el ? el.value : "ucs";
        }

        window.findRouteP2 = async () => {
            const res = await fetch("/api/practical/2/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    mode: "single",
                    algorithm: selectedAlgo(),
                    start: startEl.value,
                    goal: goalEl.value
                })
            });
            renderSingleRoute(await res.json());
        };

        window.compareAllP2 = async () => {
            const res = await fetch("/api/practical/2/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    mode: "compare",
                    start: startEl.value,
                    goal: goalEl.value
                })
            });
            renderCompare(await res.json());
        };

        window.runP2 = window.compareAllP2;

        // ----------------------------------------------------------------------
        // Practical 2: Animated Water Tank State & Engine (DLS Search)
        // ----------------------------------------------------------------------
        const waterTankState = {
            tankA: 0,
            capA: 5,
            tankB: 0,
            capB: 3,
            goal: 4,
            limit: 6,
            signal: "NORMAL",
            signalColor: "blue",
            signalLabel: "STANDBY: System Ready",
            activeFlow: "idle",
            dlsResult: null,
            currentStep: 0,
            isPlaying: false,
            timer: null,
            playSpeed: 1400,
            activeMode: "route"
        };

        window.setPractical2Mode = (mode) => {
            waterTankState.activeMode = mode;
            const routeControls = document.getElementById("p2_route_controls");
            const waterControls = document.getElementById("p2_water_controls");
            const routeBtn = document.getElementById("p2_mode_route_btn");
            const waterBtn = document.getElementById("p2_mode_water_btn");
            const titleEl = document.getElementById("p2_header_title");
            const subEl = document.getElementById("p2_header_sub");

            if (mode === "water") {
                if (routeControls) routeControls.style.display = "none";
                if (waterControls) waterControls.style.display = "block";
                if (routeBtn) routeBtn.classList.remove("active");
                if (waterBtn) waterBtn.classList.add("active");
                if (titleEl) titleEl.innerHTML = "💧 ANIMATED WATER TANK SYSTEM (DEPTH-LIMITED SEARCH)";
                if (subEl) subEl.innerHTML = "Add Water · Remove Water · Inflow & Drain Valves · Signal Sensor Indicator";
                renderWaterTankUI();
            } else {
                if (routeControls) routeControls.style.display = "block";
                if (waterControls) waterControls.style.display = "none";
                if (routeBtn) routeBtn.classList.add("active");
                if (waterBtn) waterBtn.classList.remove("active");
                if (titleEl) titleEl.innerHTML = "🚚 AI DELIVERY ROUTE PLANNER";
                if (subEl) subEl.innerHTML = "BFS · DFS · Uniform-Cost Search on a real road network";
                window.compareAllP2();
            }
        };

        window.updateWaterTankGoal = () => {
            const el = document.getElementById("p2_dls_goal");
            if (el) waterTankState.goal = parseInt(el.value) || 4;
            evaluateWaterTankSignal();
            renderWaterTankUI();
        };

        function evaluateWaterTankSignal() {
            if (waterTankState.tankA === waterTankState.goal) {
                waterTankState.signal = "TARGET_REACHED";
                waterTankState.signalColor = "green";
                waterTankState.signalLabel = `SAFE: Target ${waterTankState.goal}L Achieved in Tank A!`;
            } else if (waterTankState.tankA === waterTankState.capA || waterTankState.tankB === waterTankState.capB) {
                waterTankState.signal = "LIMIT_ALERT";
                waterTankState.signalColor = "red";
                waterTankState.signalLabel = "HIGH LEVEL ALERT: Tank at 100% capacity";
            } else if (waterTankState.activeFlow.startsWith("inflow")) {
                waterTankState.signal = "ADDING_WATER";
                waterTankState.signalColor = "amber";
                waterTankState.signalLabel = "VALVE OPEN: Adding Water (Inflow Active)";
            } else if (waterTankState.activeFlow.startsWith("outflow")) {
                waterTankState.signal = "REMOVING_WATER";
                waterTankState.signalColor = "amber";
                waterTankState.signalLabel = "VALVE OPEN: Removing Water (Drain Active)";
            } else if (waterTankState.activeFlow.startsWith("pour")) {
                waterTankState.signal = "TRANSFERRING";
                waterTankState.signalColor = "amber";
                waterTankState.signalLabel = "TRANSFER VALVE: Pouring Water between Tanks";
            } else if (waterTankState.tankA === 0 && waterTankState.tankB === 0) {
                waterTankState.signal = "EMPTY";
                waterTankState.signalColor = "blue";
                waterTankState.signalLabel = "SYSTEM READY: Tanks Empty (0L)";
            } else {
                waterTankState.signal = "NORMAL";
                waterTankState.signalColor = "blue";
                waterTankState.signalLabel = "STANDBY: Normal Operation";
            }
        }

        window.manualAddWater = (tank) => {
            pauseWaterAnimation();
            if (tank === "A") {
                if (waterTankState.tankA < waterTankState.capA) {
                    waterTankState.tankA = Math.min(waterTankState.capA, waterTankState.tankA + 1);
                    waterTankState.activeFlow = "inflow_a";
                }
            } else {
                if (waterTankState.tankB < waterTankState.capB) {
                    waterTankState.tankB = Math.min(waterTankState.capB, waterTankState.tankB + 1);
                    waterTankState.activeFlow = "inflow_b";
                }
            }
            evaluateWaterTankSignal();
            renderWaterTankUI();
            setTimeout(() => {
                waterTankState.activeFlow = "idle";
                evaluateWaterTankSignal();
                renderWaterTankUI();
            }, 750);
        };

        window.manualRemoveWater = (tank) => {
            pauseWaterAnimation();
            if (tank === "A") {
                if (waterTankState.tankA > 0) {
                    waterTankState.tankA = Math.max(0, waterTankState.tankA - 1);
                    waterTankState.activeFlow = "outflow_a";
                }
            } else {
                if (waterTankState.tankB > 0) {
                    waterTankState.tankB = Math.max(0, waterTankState.tankB - 1);
                    waterTankState.activeFlow = "outflow_b";
                }
            }
            evaluateWaterTankSignal();
            renderWaterTankUI();
            setTimeout(() => {
                waterTankState.activeFlow = "idle";
                evaluateWaterTankSignal();
                renderWaterTankUI();
            }, 750);
        };

        window.manualPourWater = (from, to) => {
            pauseWaterAnimation();
            if (from === "A" && to === "B") {
                const amt = Math.min(waterTankState.tankA, waterTankState.capB - waterTankState.tankB);
                if (amt > 0) {
                    waterTankState.tankA -= amt;
                    waterTankState.tankB += amt;
                    waterTankState.activeFlow = "pour_ab";
                }
            } else if (from === "B" && to === "A") {
                const amt = Math.min(waterTankState.tankB, waterTankState.capA - waterTankState.tankA);
                if (amt > 0) {
                    waterTankState.tankB -= amt;
                    waterTankState.tankA += amt;
                    waterTankState.activeFlow = "pour_ba";
                }
            }
            evaluateWaterTankSignal();
            renderWaterTankUI();
            setTimeout(() => {
                waterTankState.activeFlow = "idle";
                evaluateWaterTankSignal();
                renderWaterTankUI();
            }, 850);
        };

        window.resetWaterTankP2 = () => {
            pauseWaterAnimation();
            waterTankState.tankA = 0;
            waterTankState.tankB = 0;
            waterTankState.activeFlow = "idle";
            waterTankState.dlsResult = null;
            waterTankState.currentStep = 0;
            evaluateWaterTankSignal();
            renderWaterTankUI();
        };

        window.runDlsSolverP2 = async () => {
            pauseWaterAnimation();
            const goalEl = document.getElementById("p2_dls_goal");
            const limitEl = document.getElementById("p2_dls_limit");
            const goalVal = goalEl ? parseInt(goalEl.value) : 4;
            const limitVal = limitEl ? parseInt(limitEl.value) : 6;
            waterTankState.goal = goalVal;
            waterTankState.limit = limitVal;

            const res = await fetch("/api/practical/2/dls-water-tank", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    limit: limitVal,
                    goal: goalVal,
                    capacity_a: waterTankState.capA,
                    capacity_b: waterTankState.capB,
                    start_a: waterTankState.tankA,
                    start_b: waterTankState.tankB
                })
            });
            const data = await res.json();
            waterTankState.dlsResult = data;
            waterTankState.currentStep = 0;

            if (data.success && data.steps && data.steps.length > 0) {
                applyWaterStep(0);
                renderWaterTankUI();
                playWaterAnimation();
            } else {
                waterTankState.signal = "CUTOFF_ALERT";
                waterTankState.signalColor = "red";
                waterTankState.signalLabel = `DEPTH CUTOFF: No plan within limit d=${limitVal}`;
                renderWaterTankUI();
            }
        };

        window.showDlsWaterTankP2 = async () => {
            window.setPractical2Mode("water");
            window.runDlsSolverP2();
        };

        function applyWaterStep(idx) {
            const steps = waterTankState.dlsResult?.steps || [];
            if (!steps[idx]) return;
            const s = steps[idx];
            waterTankState.currentStep = idx;
            waterTankState.tankA = s.tank_a;
            waterTankState.tankB = s.tank_b;
            waterTankState.activeFlow = s.flow || "idle";
            waterTankState.signal = s.signal;
            waterTankState.signalColor = s.signal_color;
            waterTankState.signalLabel = s.signal_label;
        }

        function playWaterAnimation() {
            pauseWaterAnimation();
            const steps = waterTankState.dlsResult?.steps || [];
            if (steps.length === 0) return;
            waterTankState.isPlaying = true;

            const tick = () => {
                if (!waterTankState.isPlaying) return;
                if (waterTankState.currentStep < steps.length - 1) {
                    waterTankState.currentStep++;
                    applyWaterStep(waterTankState.currentStep);
                    renderWaterTankUI();
                    waterTankState.timer = setTimeout(tick, waterTankState.playSpeed);
                } else {
                    waterTankState.isPlaying = false;
                    renderWaterTankUI();
                }
            };
            waterTankState.timer = setTimeout(tick, waterTankState.playSpeed);
            renderWaterTankUI();
        }

        function pauseWaterAnimation() {
            waterTankState.isPlaying = false;
            if (waterTankState.timer) {
                clearTimeout(waterTankState.timer);
                waterTankState.timer = null;
            }
        }

        window.toggleWaterPlay = () => {
            if (waterTankState.isPlaying) {
                pauseWaterAnimation();
                renderWaterTankUI();
            } else {
                const steps = waterTankState.dlsResult?.steps || [];
                if (waterTankState.currentStep >= steps.length - 1) {
                    waterTankState.currentStep = 0;
                    applyWaterStep(0);
                }
                playWaterAnimation();
            }
        };

        window.stepNextWater = () => {
            pauseWaterAnimation();
            const steps = waterTankState.dlsResult?.steps || [];
            if (waterTankState.currentStep < steps.length - 1) {
                waterTankState.currentStep++;
                applyWaterStep(waterTankState.currentStep);
                renderWaterTankUI();
            }
        };

        window.stepPrevWater = () => {
            pauseWaterAnimation();
            if (waterTankState.currentStep > 0) {
                waterTankState.currentStep--;
                applyWaterStep(waterTankState.currentStep);
                renderWaterTankUI();
            }
        };

        window.setWaterSpeed = (speed) => {
            waterTankState.playSpeed = speed;
            renderWaterTankUI();
        };

        function renderWaterTankUI() {
            const container = document.getElementById("p2_output_container");
            if (!container) return;

            const st = waterTankState;
            const pctA = Math.round((st.tankA / st.capA) * 100);
            const pctB = Math.round((st.tankB / st.capB) * 100);

            // Flow classes
            const streamA = st.activeFlow === "inflow_a" ? "active" : "";
            const streamB = st.activeFlow === "inflow_b" ? "active" : "";
            const drainA = st.activeFlow === "outflow_a" ? "active" : "";
            const drainB = st.activeFlow === "outflow_b" ? "active" : "";
            const transferClass = st.activeFlow === "pour_ab" ? "active-a-to-b" : (st.activeFlow === "pour_ba" ? "active-b-to-a" : "");

            // Sensor status badges
            const badgeA = st.tankA === st.goal ? "bg-success" : (st.tankA === st.capA ? "bg-danger" : (st.tankA === 0 ? "bg-secondary" : "bg-primary"));
            const textA = st.tankA === st.goal ? "TARGET REACHED" : (st.tankA === st.capA ? "MAX 100%" : (st.tankA === 0 ? "EMPTY" : "NORMAL"));

            const badgeB = st.tankB === st.capB ? "bg-danger" : (st.tankB === 0 ? "bg-secondary" : "bg-info text-dark");
            const textB = st.tankB === st.capB ? "MAX 100%" : (st.tankB === 0 ? "EMPTY" : "NORMAL");

            const flowDesc = {
                "inflow_a": "Inflow Valve A Open (+Water)",
                "inflow_b": "Inflow Valve B Open (+Water)",
                "outflow_a": "Drain Valve A Open (-Water)",
                "outflow_b": "Drain Valve B Open (-Water)",
                "pour_ab": "Transferring: Tank A -> Tank B",
                "pour_ba": "Transferring: Tank B -> Tank A",
                "idle": "All Valves Closed (Idle)"
            }[st.activeFlow] || "Standby";

            const steps = st.dlsResult?.steps || [];
            const hasSteps = steps.length > 0;
            const currentStepObj = steps[st.currentStep] || {};

            let html = `
            <div class="water-tank-stage anim-fade-up">
                <!-- Top Signal Status Beacon -->
                <div class="signal-beacon-card mb-3">
                    <div class="signal-led-wrapper">
                        <span class="signal-led signal-${st.signalColor}"></span>
                        <div>
                            <div class="fw-bold fs-6">
                                SIGNAL BEACON: 
                                <span class="signal-status-badge badge-${st.signalColor}">${st.signalLabel}</span>
                            </div>
                            <small class="text-white-50">Photoelectric Level Sensor & Depth-Limited Search Valve Controller</small>
                        </div>
                    </div>
                    <div class="d-flex flex-wrap align-items-center gap-2">
                        <span class="badge bg-dark border border-secondary text-info">
                            <i class="fas fa-bullseye me-1"></i>Goal: ${st.goal}L in Tank A
                        </span>
                        <span class="badge bg-dark border border-secondary text-warning">
                            <i class="fas fa-layer-group me-1"></i>Depth Limit: ${st.limit}
                        </span>
                    </div>
                </div>

                <!-- Animated Water Tanks Simulation Area -->
                <div class="tank-system-wrapper">
                    <!-- Tank A Column -->
                    <div class="tank-column">
                        <div class="inflow-pipe-fixture" title="Supply Pipe A (Inflow)"></div>
                        <div class="inflow-stream ${streamA}" style="height: 190px;"></div>

                        <div class="acrylic-tank tank-a">
                            <div class="ruler-ticks">
                                <span class="tick-mark">5L</span>
                                <span class="tick-mark">4L</span>
                                <span class="tick-mark">3L</span>
                                <span class="tick-mark">2L</span>
                                <span class="tick-mark">1L</span>
                                <span class="tick-mark">0L</span>
                            </div>
                            <div class="water-body" style="height: ${pctA}%;">
                                <div class="water-surface-wave"></div>
                            </div>
                            <div class="tank-badge-overlay">
                                <div class="tank-litres-text">${st.tankA}L</div>
                                <div class="tank-pct-text">${pctA}% Full</div>
                            </div>
                        </div>

                        <div class="outflow-pipe-fixture" title="Drain Valve A"></div>
                        <div class="outflow-stream ${drainA}"></div>

                        <div class="fw-bold small mt-2">Tank A (Capacity: 5L)</div>
                        <div class="btn-group btn-group-sm mt-1">
                            <button class="btn btn-outline-primary btn-sm py-0 px-2" onclick="window.manualAddWater('A')" title="Add 1L water to Tank A">+ Add 1L</button>
                            <button class="btn btn-outline-secondary btn-sm py-0 px-2" onclick="window.manualRemoveWater('A')" title="Remove 1L water from Tank A">- Drain 1L</button>
                        </div>
                    </div>

                    <!-- Cross-Transfer Bridge Pipe -->
                    <div class="transfer-bridge-pipe" title="Cross-Transfer Pipe between Tanks">
                        <div class="transfer-stream ${transferClass}"></div>
                    </div>

                    <!-- Tank B Column -->
                    <div class="tank-column">
                        <div class="inflow-pipe-fixture" title="Supply Pipe B (Inflow)"></div>
                        <div class="inflow-stream ${streamB}" style="height: 140px;"></div>

                        <div class="acrylic-tank tank-b">
                            <div class="ruler-ticks">
                                <span class="tick-mark">3L</span>
                                <span class="tick-mark">2L</span>
                                <span class="tick-mark">1L</span>
                                <span class="tick-mark">0L</span>
                            </div>
                            <div class="water-body tank-b-water" style="height: ${pctB}%;">
                                <div class="water-surface-wave"></div>
                            </div>
                            <div class="tank-badge-overlay">
                                <div class="tank-litres-text">${st.tankB}L</div>
                                <div class="tank-pct-text">${pctB}% Full</div>
                            </div>
                        </div>

                        <div class="outflow-pipe-fixture" title="Drain Valve B"></div>
                        <div class="outflow-stream ${drainB}"></div>

                        <div class="fw-bold small mt-2">Tank B (Capacity: 3L)</div>
                        <div class="btn-group btn-group-sm mt-1">
                            <button class="btn btn-outline-info btn-sm py-0 px-2" onclick="window.manualAddWater('B')" title="Add 1L water to Tank B">+ Add 1L</button>
                            <button class="btn btn-outline-secondary btn-sm py-0 px-2" onclick="window.manualRemoveWater('B')" title="Remove 1L water from Tank B">- Drain 1L</button>
                        </div>
                    </div>
                </div>

                <!-- Live Sensor Readouts Bar -->
                <div class="tank-sensors-grid">
                    <div class="sensor-box">
                        <div class="text-muted small">Sensor A (Volume)</div>
                        <div class="fw-bold">${st.tankA} / ${st.capA} Litres</div>
                        <span class="badge ${badgeA}">${textA}</span>
                    </div>
                    <div class="sensor-box">
                        <div class="text-muted small">Sensor B (Volume)</div>
                        <div class="fw-bold">${st.tankB} / ${st.capB} Litres</div>
                        <span class="badge ${badgeB}">${textB}</span>
                    </div>
                    <div class="sensor-box">
                        <div class="text-muted small">Flow Sensor</div>
                        <div class="fw-bold text-truncate">${flowDesc}</div>
                        <span class="badge bg-secondary">${st.activeFlow.toUpperCase()}</span>
                    </div>
                    <div class="sensor-box">
                        <div class="text-muted small">DLS Search Telemetry</div>
                        <div class="fw-bold">${hasSteps ? `Step ${st.currentStep + 1} / ${steps.length}` : "Interactive Mode"}</div>
                        <span class="badge bg-dark text-info">Depth Limit: ${st.limit}</span>
                    </div>
                </div>`;

            // If DLS plan is available, show player and timeline
            if (hasSteps) {
                html += `
                <!-- Step Playback Controls -->
                <div class="dls-player-bar">
                    <div class="d-flex align-items-center gap-2">
                        <button class="btn btn-sm btn-primary-custom" onclick="window.toggleWaterPlay()">
                            <i class="fas ${st.isPlaying ? "fa-pause" : "fa-play"} me-1"></i> ${st.isPlaying ? "Pause" : "Play Animation"}
                        </button>
                        <button class="btn btn-sm btn-outline-secondary" onclick="window.stepPrevWater()" ${st.currentStep === 0 ? "disabled" : ""}>
                            <i class="fas fa-step-backward"></i>
                        </button>
                        <button class="btn btn-sm btn-outline-secondary" onclick="window.stepNextWater()" ${st.currentStep >= steps.length - 1 ? "disabled" : ""}>
                            <i class="fas fa-step-forward"></i>
                        </button>
                        <span class="small fw-bold ms-2 text-primary">
                            Step ${st.currentStep + 1} of ${steps.length}: ${currentStepObj.action || "Start"}
                        </span>
                    </div>
                    <div class="d-flex align-items-center gap-2">
                        <span class="small text-muted">Speed:</span>
                        <div class="btn-group btn-group-sm">
                            <button class="btn btn-outline-secondary ${st.playSpeed === 2000 ? "active" : ""}" onclick="window.setWaterSpeed(2000)">0.7x</button>
                            <button class="btn btn-outline-secondary ${st.playSpeed === 1400 ? "active" : ""}" onclick="window.setWaterSpeed(1400)">1x</button>
                            <button class="btn btn-outline-secondary ${st.playSpeed === 800 ? "active" : ""}" onclick="window.setWaterSpeed(800)">1.8x</button>
                        </div>
                    </div>
                </div>

                <!-- DLS Step Sequence Table -->
                <div class="mt-3">
                    <h6 class="fw-bold mb-2"><i class="fas fa-list-ol me-2 text-primary"></i>DLS State Space Exploration Plan</h6>
                    <div class="table-responsive">
                        <table class="table table-bordered table-custom table-sm">
                            <thead>
                                <tr>
                                    <th>Step</th>
                                    <th>Action</th>
                                    <th>Tank A (5L)</th>
                                    <th>Tank B (3L)</th>
                                    <th>Flow Type</th>
                                    <th>Signal Status</th>
                                </tr>
                            </thead>
                            <tbody>`;
                steps.forEach((s, i) => {
                    const isCurr = i === st.currentStep;
                    const rowClass = isCurr ? "table-primary fw-bold" : "";
                    html += `
                                <tr class="${rowClass}" style="cursor:pointer;" onclick="window.selectWaterStep(${i})">
                                    <td>${isCurr ? '<i class="fas fa-arrow-right text-primary me-1"></i>' : ''}${s.step}</td>
                                    <td>${s.action}</td>
                                    <td>${s.tank_a}L (${s.tank_a_pct}%)</td>
                                    <td>${s.tank_b}L (${s.tank_b_pct}%)</td>
                                    <td><code>${s.flow}</code></td>
                                    <td><span class="badge badge-${s.signal_color}">${s.signal}</span></td>
                                </tr>`;
                });
                html += `
                            </tbody>
                        </table>
                    </div>
                    <p class="small text-muted mb-0">
                        <b>DLS Result:</b> ${st.dlsResult.output_summary} 
                        (Nodes explored = ${st.dlsResult.nodes_explored}, Execution time = ${st.dlsResult.execution_time_ms} ms)
                    </p>
                </div>`;
            } else if (st.dlsResult && !st.dlsResult.success) {
                html += `
                <div class="alert alert-danger mt-3 py-2">
                    <i class="fas fa-exclamation-triangle me-2"></i>
                    <b>DLS Search Cutoff:</b> ${st.dlsResult.message}
                </div>`;
            }

            html += `</div>`;
            UIHelpers.setOutput(container, html);
        }

        window.selectWaterStep = (idx) => {
            pauseWaterAnimation();
            applyWaterStep(idx);
            renderWaterTankUI();
        };

        window.loadExampleP2 = () => {
            startEl.value = "Warehouse";
            goalEl.value = "Market";
            const ucs = document.querySelector('input[name="p2_algo"][value="ucs"]');
            if (ucs) ucs.checked = true;
            window.setPractical2Mode("route");
            window.compareAllP2();
        };

        window.resetP2 = () => {
            startEl.value = "Warehouse";
            goalEl.value = "Market";
            window.setPractical2Mode("route");
        };

        function mapSvg(graph, path, positions) {
            const pathSet = new Set();
            for (let i = 0; i < (path || []).length - 1; i++) pathSet.add(`${path[i]}|${path[i + 1]}`);
            let edges = "";
            Object.entries(graph || {}).forEach(([u, neigh]) => {
                neigh.forEach(([v, w]) => {
                    const a = positions[u], b = positions[v];
                    if (!a || !b) return;
                    const on = pathSet.has(`${u}|${v}`) || pathSet.has(`${v}|${u}`);
                    edges += `<line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" class="map-edge ${on ? "on-path" : ""}"/>
                        <text x="${(a.x + b.x) / 2}" y="${(a.y + b.y) / 2 - 6}" class="map-weight">${w}</text>`;
                });
            });
            let nodes = "";
            Object.entries(positions || {}).forEach(([name, p]) => {
                const on = (path || []).includes(name);
                const isStart = path && path[0] === name;
                const isGoal = path && path[path.length - 1] === name;
                nodes += `<circle cx="${p.x}" cy="${p.y}" r="18" class="map-node ${isStart ? "start" : isGoal ? "goal" : on ? "on-path" : ""}"/>
                    <text x="${p.x}" y="${p.y + 34}" class="map-label">${name}</text>`;
            });
            return `<svg viewBox="0 0 760 400" class="city-map-svg">${edges}${nodes}</svg>`;
        }

        function renderSingleRoute(data) {
            const container = document.getElementById("p2_output_container");
            const r = data.result || {};
            const path = r.path || [];
            let html = UIHelpers.sceneBanner(2, [
                { icon: "fa-truck", val: data.start, lbl: "Start" },
                { icon: "fa-flag-checkered", val: data.goal, lbl: "Destination" },
                { icon: "fa-coins", val: r.path_cost + " units", lbl: "Total Cost" },
                { icon: "fa-project-diagram", val: r.nodes_explored, lbl: "Nodes Explored" }
            ]);
            html += `<div class="search-result-card anim-fade-up">
                <h5 class="fw-bold mb-3">SEARCH RESULT</h5>
                <div class="row g-2 mb-3">
                    <div class="col-md-6"><b>Algorithm</b>: ${r.algorithm}</div>
                    <div class="col-md-6"><b>Goal</b>: ${r.goal_reached ? "✓ Destination Reached" : "✗ Not reached"}</div>
                    <div class="col-md-12"><b>Route</b>: <span class="route-pill">${path.join(" → ") || "—"}</span></div>
                    <div class="col-md-3"><b>Total Cost</b>: ${r.path_cost} units</div>
                    <div class="col-md-3"><b>Path Length</b>: ${r.path_length}</div>
                    <div class="col-md-3"><b>Nodes Explored</b>: ${r.nodes_explored}</div>
                    <div class="col-md-3"><b>Execution Time</b>: ${r.execution_time_sec} s</div>
                </div>
                ${mapSvg(data.graph, path, data.positions)}
            </div>`;
            UIHelpers.setOutput(container, html);
        }

        function renderCompare(data) {
            const container = document.getElementById("p2_output_container");
            const best = (data.ucs && data.ucs.path) || [];
            let html = UIHelpers.sceneBanner(2, [
                { icon: "fa-truck", val: data.start, lbl: "Start" },
                { icon: "fa-flag-checkered", val: data.goal, lbl: "Destination" },
                { icon: "fa-coins", val: data.ucs.path_cost + " units", lbl: "UCS Cost" },
                { icon: "fa-balance-scale", val: "3", lbl: "Algorithms" }
            ]);
            html += `<div class="route-nodes mb-3">`;
            best.forEach((n, i) => {
                const cls = i === 0 ? "start" : (i === best.length - 1 ? "goal" : "on-path");
                html += `<div class="route-node ${cls}" style="animation-delay:${i * 0.08}s">${n}</div>`;
                if (i < best.length - 1) html += `<span class="route-arrow">→</span>`;
            });
            html += `</div>${mapSvg(data.graph, best, data.positions)}
                <h6 class="fw-bold mt-3 mb-2">COMPARE ALL ALGORITHMS</h6>
                <div class="table-responsive"><table class="table table-bordered table-custom">
                <thead><tr><th>Algorithm</th><th>Route</th><th>Path Length</th><th>Cost</th><th>Nodes Explored</th><th>Time (ms)</th></tr></thead><tbody>`;
            (data.comparison || []).forEach((r, i) => {
                html += `<tr class="anim-step" style="animation-delay:${i * 0.06}s">
                    <td><b>${r.algorithm}</b></td>
                    <td><small>${r.path}</small></td>
                    <td>${r.path_length}</td>
                    <td><b>${r.path_cost}</b></td>
                    <td>${r.nodes_explored}</td>
                    <td>${r.time_ms}</td>
                </tr>`;
            });
            html += `</tbody></table></div>
                <p class="small text-muted mt-2 mb-0">Syllabus focus: compare search cost and path quality — UCS finds the lowest travel cost; BFS minimizes hops; DFS may take longer routes.</p>`;
            UIHelpers.setOutput(container, html);
        }
    },

    // ==========================================================================
    // PRACTICAL 3: AI HOSPITAL PATH PLANNER (A*)
    // ==========================================================================
    initPractical_3() {
        const startEl = document.getElementById("p3_start");
        const goalEl = document.getElementById("p3_goal");

        function selectedHeuristic() {
            const el = document.querySelector('input[name="p3_heuristic"]:checked');
            return el ? el.value : "manhattan";
        }

        window.findRouteP3 = async () => {
            const res = await fetch("/api/practical/3/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    mode: "single",
                    heuristic: selectedHeuristic(),
                    start: startEl.value,
                    goal: goalEl.value
                })
            });
            renderSingleP3(await res.json());
        };

        window.compareHeuristicsP3 = async () => {
            const res = await fetch("/api/practical/3/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    mode: "compare",
                    start: startEl.value,
                    goal: goalEl.value
                })
            });
            renderCompareP3(await res.json());
        };

        window.runP3 = window.findRouteP3;

        window.loadExampleP3 = () => {
            startEl.value = "Pharmacy";
            goalEl.value = "Emergency";
            const m = document.querySelector('input[name="p3_heuristic"][value="manhattan"]');
            if (m) m.checked = true;
            window.compareHeuristicsP3();
        };

        window.resetP3 = () => {
            startEl.value = "Pharmacy";
            goalEl.value = "Emergency";
            document.getElementById("p3_output_container").innerHTML =
                `<div class="output-empty"><i class="fas fa-hospital fa-2x mb-2 d-block" style="color:var(--teal)"></i>Select locations, then <b>Find Optimal Route</b> or <b>Compare Heuristics</b>.</div>`;
        };

        function hospitalMapSvg(graph, path, positions) {
            const pathSet = new Set();
            for (let i = 0; i < (path || []).length - 1; i++) pathSet.add(`${path[i]}|${path[i + 1]}`);
            let edges = "";
            Object.entries(graph || {}).forEach(([u, neigh]) => {
                neigh.forEach(([v, w]) => {
                    const a = positions[u], b = positions[v];
                    if (!a || !b) return;
                    const on = pathSet.has(`${u}|${v}`) || pathSet.has(`${v}|${u}`);
                    edges += `<line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" class="map-edge ${on ? "on-path" : ""}"/>
                        <text x="${(a.x + b.x) / 2}" y="${(a.y + b.y) / 2 - 8}" class="map-weight">${w}</text>`;
                });
            });
            let nodes = "";
            Object.entries(positions || {}).forEach(([name, p]) => {
                const on = (path || []).includes(name);
                const isStart = path && path[0] === name;
                const isGoal = path && path[path.length - 1] === name;
                nodes += `<circle cx="${p.x}" cy="${p.y}" r="20" class="map-node ${isStart ? "start" : isGoal ? "goal" : on ? "on-path" : ""}"/>
                    <text x="${p.x}" y="${p.y + 4}" class="map-node-icon">${isStart ? "P" : isGoal ? "E" : "·"}</text>
                    <text x="${p.x}" y="${p.y + 38}" class="map-label">${name}</text>`;
            });
            return `<svg viewBox="0 0 680 420" class="city-map-svg hospital-map-svg">${edges}${nodes}</svg>`;
        }

        function formulaBox() {
            return `<div class="formula-card mb-3">
                <div class="fw-bold mb-1">Why A*? &nbsp; f(n) = g(n) + h(n)</div>
                <div class="row g-2 small">
                    <div class="col-md-4"><b>g(n)</b> — actual cost from start</div>
                    <div class="col-md-4"><b>h(n)</b> — estimated cost to goal</div>
                    <div class="col-md-4"><b>f(n)</b> — total estimated cost</div>
                </div>
            </div>`;
        }

        function renderSingleP3(data) {
            const container = document.getElementById("p3_output_container");
            const r = data.result || {};
            const path = r.path || [];
            let html = UIHelpers.sceneBanner(3, [
                { icon: "fa-pills", val: data.start, lbl: "Start" },
                { icon: "fa-ambulance", val: data.goal, lbl: "Destination" },
                { icon: "fa-coins", val: r.path_cost, lbl: "Total Cost" },
                { icon: "fa-project-diagram", val: r.nodes_explored, lbl: "Nodes Explored" }
            ]);
            html += formulaBox();
            html += `<div class="search-result-card anim-fade-up mb-3">
                <h5 class="fw-bold mb-3">AI RESULT</h5>
                <div class="row g-2 mb-2">
                    <div class="col-md-6"><b>Algorithm</b>: A*</div>
                    <div class="col-md-6"><b>Heuristic</b>: ${r.heuristic_label}</div>
                    <div class="col-md-12"><b>Route</b>: <span class="route-pill">${r.route || "—"}</span></div>
                    <div class="col-md-3"><b>Total Cost</b>: ${r.path_cost}</div>
                    <div class="col-md-3"><b>Nodes Explored</b>: ${r.nodes_explored}</div>
                    <div class="col-md-3"><b>Path Length</b>: ${r.path_length}</div>
                    <div class="col-md-3"><b>Time</b>: ${r.execution_time_sec} s</div>
                </div>
                <div class="mb-2">${r.goal_reached ? '<span class="badge bg-success">✓ Destination Reached</span>' : '<span class="badge bg-danger">✗ Not reached</span>'}</div>
                ${hospitalMapSvg(data.graph, path, data.positions)}
            </div>`;

            html += `<h6 class="fw-bold mb-2">A* SEARCH PROCESS</h6>
                <div class="table-responsive"><table class="table table-bordered table-custom">
                <thead><tr><th>Step</th><th>Current Node</th><th>g(n)</th><th>h(n)</th><th>f(n)</th></tr></thead><tbody>`;
            (r.steps || []).forEach((s, i) => {
                html += `<tr class="anim-step" style="animation-delay:${i * 0.05}s">
                    <td><b>${s.step}</b></td>
                    <td>${s.current_node}</td>
                    <td>${s.g}</td>
                    <td>${s.h}</td>
                    <td><b>${s.f}</b></td>
                </tr>`;
            });
            html += `</tbody></table></div>
                <p class="small text-muted mb-0">A* always expands the open node with the smallest f(n) until the goal is reached.</p>`;
            UIHelpers.setOutput(container, html);
        }

        function renderCompareP3(data) {
            const container = document.getElementById("p3_output_container");
            const best = (data.manhattan && data.manhattan.path) || [];
            let html = UIHelpers.sceneBanner(3, [
                { icon: "fa-pills", val: data.start, lbl: "Start" },
                { icon: "fa-ambulance", val: data.goal, lbl: "Destination" },
                { icon: "fa-balance-scale", val: "3", lbl: "Heuristics" },
                { icon: "fa-route", val: data.manhattan.path_cost, lbl: "Best Cost" }
            ]);
            html += formulaBox();
            html += hospitalMapSvg(data.graph, best, data.positions);
            html += `<h6 class="fw-bold mt-3 mb-2">COMPARE HEURISTICS</h6>
                <div class="table-responsive mb-3"><table class="table table-bordered table-custom">
                <thead><tr><th>Heuristic</th><th>Path</th><th>Path Cost</th><th>Nodes Explored</th><th>Time</th></tr></thead><tbody>`;
            (data.comparison || []).forEach((c, i) => {
                html += `<tr class="anim-step" style="animation-delay:${i * 0.06}s">
                    <td><b>${c.heuristic}</b><br><small class="text-muted">${c.formula}</small></td>
                    <td><small>${c.path}</small></td>
                    <td><b>${c.path_cost}</b></td>
                    <td>${c.nodes_expanded}</td>
                    <td>${c.time_sec} s</td>
                </tr>`;
            });
            html += `</tbody></table></div>`;

            html += `<div class="row g-3 mb-3">
                <div class="col-md-6">
                    <h6 class="fw-bold">BEST PATH COST</h6>
                    ${(data.comparison || []).map(c => `
                        <div class="bar-row"><span>${c.heuristic}</span>
                        <div class="bar-track"><div class="bar-fill cost" style="width:${c.cost_bar_pct}%"></div></div>
                        <b>${c.path_cost}</b></div>`).join("")}
                </div>
                <div class="col-md-6">
                    <h6 class="fw-bold">NODES EXPLORED</h6>
                    ${(data.comparison || []).map(c => `
                        <div class="bar-row"><span>${c.heuristic}</span>
                        <div class="bar-track"><div class="bar-fill nodes" style="width:${c.nodes_bar_pct}%"></div></div>
                        <b>${c.nodes_expanded}</b></div>`).join("")}
                </div>
            </div>`;

            html += `<div class="alert alert-light border small mb-0">${data.educational_note || ""}</div>`;
            UIHelpers.setOutput(container, html);
        }
    },

    // ==========================================================================
    // PRACTICAL 4: AI GAME ARENA (TTT · Connect Four · Nim)
    // ==========================================================================
    initPractical_4() {
        const state = {
            game: null,
            gameOver: false,
            thinking: false,
            ttt: ["", "", "", "", "", "", "", "", ""],
            c4: null,
            nimStones: 7,
            score: { human: 0, ai: 0, draw: 0 },
            lastResult: null
        };

        const root = () => document.getElementById("p4_arena_root");
        const statusEl = () => document.getElementById("p4_status");

        function algo() {
            const el = document.querySelector('input[name="p4_algo"]:checked');
            return el ? el.value : "alphabeta";
        }
        function difficulty() {
            const el = document.querySelector('input[name="p4_diff"]:checked');
            return el ? el.value : "hard";
        }
        function setStatus(html) {
            if (statusEl()) statusEl().innerHTML = html;
        }
        function paintScore() {
            const h = document.getElementById("p4_score_human");
            const a = document.getElementById("p4_score_ai");
            const d = document.getElementById("p4_score_draw");
            if (h) h.textContent = state.score.human;
            if (a) a.textContent = state.score.ai;
            if (d) d.textContent = state.score.draw;
        }

        function updateScore(winner, game) {
            if (!winner) return;
            if (winner === "Draw") state.score.draw += 1;
            else if (game === "ttt") {
                if (winner === "O") state.score.human += 1;
                else if (winner === "X") state.score.ai += 1;
            } else if (game === "connect4") {
                if (winner === "R") state.score.human += 1;
                else if (winner === "Y") state.score.ai += 1;
            } else if (game === "nim") {
                if (winner === "Human") state.score.human += 1;
                else if (winner === "AI") state.score.ai += 1;
            }
            paintScore();
        }

        function renderAnalysis(stats, resultLabel) {
            if (!stats) return;
            const box = document.getElementById("p4_stats_container");
            const out = document.getElementById("p4_output_container");
            const html = `
                <div class="ai-panel anim-fade-up">
                    <div class="fw-bold mb-2">AI PERFORMANCE</div>
                    <div class="row g-2 small">
                        <div class="col-md-6"><b>Algorithm</b>: ${stats.algorithm || "—"}</div>
                        <div class="col-md-6"><b>Difficulty</b>: ${stats.difficulty || "—"}</div>
                        <div class="col-md-6"><b>Moves Evaluated</b>: ${stats.moves_evaluated ?? stats.alpha_beta_nodes ?? "—"}</div>
                        <div class="col-md-6"><b>Search Depth</b>: ${stats.search_depth ?? "—"}</div>
                        <div class="col-md-6"><b>AI Thinking</b>: ${stats.thinking_sec ?? "—"} sec</div>
                        <div class="col-md-6"><b>Result</b>: ${resultLabel || "In progress"}</div>
                    </div>
                    ${stats.pure_minimax_nodes != null ? `<hr class="my-2"><div class="small"><b>Minimax nodes</b>: ${stats.pure_minimax_nodes} · <b>Alpha-Beta nodes</b>: ${stats.alpha_beta_nodes} · <b>Saved</b>: ${stats.computation_saved_pct || 0}%</div>` : ""}
                    ${stats.note ? `<div class="small text-muted mt-1">${stats.note}</div>` : ""}
                </div>`;
            if (box) box.innerHTML = html;
            if (out) {
                UIHelpers.setOutput(out, UIHelpers.sceneBanner(4, [
                    { icon: "fa-microchip", val: stats.algorithm || "AI", lbl: "Algorithm" },
                    { icon: "fa-sitemap", val: stats.moves_evaluated ?? "—", lbl: "Nodes" },
                    { icon: "fa-layer-group", val: stats.search_depth ?? "—", lbl: "Depth" },
                    { icon: "fa-stopwatch", val: (stats.thinking_sec ?? "—") + "s", lbl: "Think" }
                ]) + html);
            }
        }

        // ---------- Game selection ----------
        function showSelect() {
            state.game = null;
            state.gameOver = false;
            state.thinking = false;
            setStatus(`<span class="badge bg-primary">Select a game to play</span>`);
            root().innerHTML = `
                <div class="arena-select anim-fade-up">
                    <h5 class="fw-bold text-center mb-3">SELECT YOUR GAME</h5>
                    <div class="row g-3">
                        <div class="col-md-4">
                            <div class="game-card">
                                <div class="game-emoji">❌⭕</div>
                                <h6>TIC-TAC-TOE</h6>
                                <p class="small text-muted">Easy · Full Minimax / Alpha-Beta</p>
                                <button class="btn btn-sm btn-primary-custom" onclick="window.startGameP4('ttt')">Play Game</button>
                            </div>
                        </div>
                        <div class="col-md-4">
                            <div class="game-card">
                                <div class="game-emoji">🔴🟡</div>
                                <h6>CONNECT FOUR</h6>
                                <p class="small text-muted">Medium · Depth-limited + eval</p>
                                <button class="btn btn-sm btn-primary-custom" onclick="window.startGameP4('connect4')">Play Game</button>
                            </div>
                        </div>
                        <div class="col-md-4">
                            <div class="game-card">
                                <div class="game-emoji">🪙</div>
                                <h6>NIM</h6>
                                <p class="small text-muted">Very easy · State search demo</p>
                                <button class="btn btn-sm btn-primary-custom" onclick="window.startGameP4('nim')">Play Game</button>
                            </div>
                        </div>
                    </div>
                </div>`;
        }

        window.showGameSelectP4 = showSelect;
        window.startGameP4 = async (game) => {
            state.game = game;
            state.gameOver = false;
            state.thinking = false;
            state.lastResult = null;
            if (game === "ttt") {
                state.ttt = ["", "", "", "", "", "", "", "", ""];
                renderTTT();
                setStatus(`<span class="badge bg-primary">Your turn — Human O · AI X</span>`);
            } else if (game === "connect4") {
                const res = await fetch("/api/practical/4/new", {
                    method: "POST", headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ game: "connect4" })
                });
                const data = await res.json();
                state.c4 = data.board;
                renderC4();
                setStatus(`<span class="badge bg-primary">Your turn — Human 🔴 · AI 🟡</span>`);
            } else {
                state.nimStones = 7;
                renderNim();
                setStatus(`<span class="badge bg-primary">Your turn — remove 1, 2 or 3 stones</span>`);
            }
        };

        window.restartGameP4 = () => {
            if (!state.game) { showSelect(); return; }
            window.startGameP4(state.game);
            setStatus(`<span class="badge bg-success">Game restarted</span>`);
            document.getElementById("p4_stats_container").innerHTML = "";
        };
        window.restartGame = window.restartGameP4;
        window.resetP4 = () => {
            state.score = { human: 0, ai: 0, draw: 0 };
            paintScore();
            showSelect();
            document.getElementById("p4_stats_container").innerHTML = "";
            const out = document.getElementById("p4_output_container");
            if (out) out.innerHTML = `<div class="output-empty"><i class="fas fa-gamepad fa-2x mb-2 d-block" style="color:var(--teal)"></i>Select a game in the AI Game Arena.</div>`;
        };
        window.loadExampleP4 = () => window.startGameP4("ttt");
        window.runP4 = () => showSelect();

        // ---------- Tic-Tac-Toe (Human O, AI X) ----------
        function renderTTT() {
            let cells = state.ttt.map((v, i) =>
                `<div class="ttt-cell ${v === "X" ? "x-mark" : v === "O" ? "o-mark" : ""} ${v ? "occupied" : ""}" data-i="${i}">${v}</div>`
            ).join("");
            root().innerHTML = `
                <div class="arena-game">
                    <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
                        <div><b>TIC-TAC-TOE AI</b> · Human: <b>O</b> · AI: <b>X</b></div>
                        <div class="d-flex gap-2">
                            <button class="btn btn-sm btn-restart" onclick="window.restartGameP4()">🔄 Restart Game</button>
                            <button class="btn btn-sm btn-outline-custom" onclick="window.showGameSelectP4()">🏠 Back to Games</button>
                        </div>
                    </div>
                    <div class="ttt-grid" id="ttt_board">${cells}</div>
                    ${state.thinking ? `<div class="text-center mt-2 text-muted"><i class="fas fa-robot me-1"></i>AI Thinking...</div>` : ""}
                </div>`;
            root().querySelectorAll(".ttt-cell").forEach(el => {
                el.addEventListener("click", () => tttClick(+el.dataset.i));
            });
        }

        async function tttClick(idx) {
            if (state.gameOver || state.thinking || state.ttt[idx]) return;
            state.ttt[idx] = "O";
            // Local win check before AI
            const localWin = (() => {
                const lines = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
                for (const [a,b,c] of lines) if (state.ttt[a] && state.ttt[a]===state.ttt[b] && state.ttt[a]===state.ttt[c]) return state.ttt[a];
                if (state.ttt.every(x => x)) return "Draw";
                return null;
            })();
            if (localWin) {
                state.gameOver = true;
                renderTTT();
                finishGame(localWin, "ttt");
                return;
            }
            state.thinking = true;
            renderTTT();
            setStatus(`<span class="badge bg-secondary">AI Thinking...</span>`);
            const res = await fetch("/api/practical/4/run", {
                method: "POST", headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ game: "ttt", board: state.ttt, algorithm: algo(), difficulty: difficulty() })
            });
            const data = await res.json();
            state.thinking = false;
            state.ttt = data.board;
            state.lastResult = data;
            renderTTT();
            renderAnalysis(data.stats, data.winner ? (data.winner === "Draw" ? "Draw" : data.winner === "X" ? "AI WINS" : "Human wins") : "In progress");
            if (data.winner) {
                state.gameOver = true;
                finishGame(data.winner, "ttt");
            } else {
                setStatus(`<span class="badge bg-primary">Your turn — Human O</span>`);
            }
        }

        // ---------- Connect Four ----------
        function renderC4() {
            const board = state.c4 || [];
            let grid = `<div class="c4-grid">`;
            for (let r = 0; r < 6; r++) {
                for (let c = 0; c < 7; c++) {
                    const v = board[r][c];
                    grid += `<div class="c4-cell ${v === "R" ? "red" : v === "Y" ? "yellow" : ""}" data-c="${c}"></div>`;
                }
            }
            grid += `</div>`;
            root().innerHTML = `
                <div class="arena-game">
                    <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
                        <div><b>CONNECT FOUR</b> · Human 🔴 · AI 🟡 · Depth-limited Minimax</div>
                        <div class="d-flex gap-2">
                            <button class="btn btn-sm btn-restart" onclick="window.restartGameP4()">🔄 Restart Game</button>
                            <button class="btn btn-sm btn-outline-custom" onclick="window.showGameSelectP4()">🏠 Back to Games</button>
                        </div>
                    </div>
                    ${grid}
                    ${state.thinking ? `<div class="text-center mt-2 text-muted"><i class="fas fa-robot me-1"></i>AI Thinking...</div>` : ""}
                    <p class="small text-muted mt-2 mb-0">Click a column to drop your disc. AI uses evaluation: 4-in-row, 3-in-row, center control, blocking.</p>
                </div>`;
            root().querySelectorAll(".c4-cell").forEach(el => {
                el.addEventListener("click", () => c4Click(+el.dataset.c));
            });
        }

        async function c4Click(col) {
            if (state.gameOver || state.thinking) return;
            state.thinking = true;
            setStatus(`<span class="badge bg-secondary">AI Thinking...</span>`);
            renderC4();
            const res = await fetch("/api/practical/4/run", {
                method: "POST", headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    game: "connect4", board: state.c4, column: col, human_first: true,
                    algorithm: algo(), difficulty: difficulty()
                })
            });
            const data = await res.json();
            state.thinking = false;
            if (data.error) {
                setStatus(`<span class="badge bg-warning text-dark">${data.error}</span>`);
                state.thinking = false;
                renderC4();
                return;
            }
            state.c4 = data.board;
            state.lastResult = data;
            renderC4();
            renderAnalysis(data.stats, data.winner ? (data.winner === "Draw" ? "Draw" : data.winner === "Y" ? "AI WINS" : "Human wins") : "In progress");
            if (data.winner) {
                state.gameOver = true;
                finishGame(data.winner, "connect4");
            } else {
                setStatus(`<span class="badge bg-primary">Your turn — drop 🔴</span>`);
            }
        }

        // ---------- Nim ----------
        function renderNim() {
            const coins = Array.from({ length: state.nimStones }, () => "🪙").join(" ");
            root().innerHTML = `
                <div class="arena-game nim-panel">
                    <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
                        <div><b>NIM GAME</b> · Last stone wins</div>
                        <div class="d-flex gap-2">
                            <button class="btn btn-sm btn-restart" onclick="window.restartGameP4()">🔄 Restart Game</button>
                            <button class="btn btn-sm btn-outline-custom" onclick="window.showGameSelectP4()">🏠 Back to Games</button>
                        </div>
                    </div>
                    <div class="nim-coins mb-2">${coins || "<span class='text-muted'>No stones left</span>"}</div>
                    <div class="mb-2"><b>Stones Remaining:</b> ${state.nimStones}</div>
                    <div class="mb-2">Remove:
                        <button class="btn btn-sm btn-outline-custom mx-1" onclick="window.nimTake(1)" ${state.nimStones < 1 || state.gameOver || state.thinking ? "disabled" : ""}>1</button>
                        <button class="btn btn-sm btn-outline-custom mx-1" onclick="window.nimTake(2)" ${state.nimStones < 2 || state.gameOver || state.thinking ? "disabled" : ""}>2</button>
                        <button class="btn btn-sm btn-outline-custom mx-1" onclick="window.nimTake(3)" ${state.nimStones < 3 || state.gameOver || state.thinking ? "disabled" : ""}>3</button>
                    </div>
                    ${state.thinking ? `<div class="text-muted"><i class="fas fa-robot me-1"></i>AI Thinking...</div>` : ""}
                    <p class="small text-muted mb-0">Current State → Possible Actions → Future States → Minimax → Best Action</p>
                </div>`;
        }

        window.nimTake = async (take) => {
            if (state.gameOver || state.thinking) return;
            state.thinking = true;
            setStatus(`<span class="badge bg-secondary">AI Thinking...</span>`);
            renderNim();
            const res = await fetch("/api/practical/4/run", {
                method: "POST", headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    game: "nim", stones: state.nimStones, take, human_first: true,
                    algorithm: algo(), difficulty: difficulty()
                })
            });
            const data = await res.json();
            state.thinking = false;
            if (data.error) {
                setStatus(`<span class="badge bg-warning text-dark">${data.error}</span>`);
                renderNim();
                return;
            }
            state.nimStones = data.stones;
            state.lastResult = data;
            renderNim();
            renderAnalysis(data.stats, data.winner ? (data.winner === "AI" ? "AI WINS" : "Human wins") : "In progress");
            if (data.winner) {
                state.gameOver = true;
                finishGame(data.winner, "nim");
            } else {
                setStatus(`<span class="badge bg-primary">AI took stones · Your turn (${state.nimStones} left)</span>`);
            }
        };

        function finishGame(winner, game) {
            updateScore(winner, game);
            let label = "Draw";
            if (game === "ttt") label = winner === "Draw" ? "Draw" : winner === "X" ? "AI WINS 🤖" : "Human wins";
            if (game === "connect4") label = winner === "Draw" ? "Draw" : winner === "Y" ? "AI WINS 🤖" : "Human wins";
            if (game === "nim") label = winner === "AI" ? "AI WINS 🤖" : "Human wins";
            setStatus(`<span class="badge ${label.includes("AI") ? "bg-danger" : label === "Draw" ? "bg-warning text-dark" : "bg-success"}">${label}</span>`);
            if (state.lastResult && state.lastResult.stats) renderAnalysis(state.lastResult.stats, label);
        }

        paintScore();
        showSelect();
    },

    // ==========================================================================
    // PRACTICAL 5: AI DECISION ARENA (Loan · Traffic · Maintenance)
    // ==========================================================================
    initPractical_5() {
        let currentApp = "loan";
        const formsRoot = () => document.getElementById("p5_forms_root");

        function markActiveBtn() {
            document.querySelectorAll(".p5-app-btn").forEach(btn => {
                btn.classList.toggle("active", btn.dataset.app === currentApp);
            });
        }

        function renderForm() {
            markActiveBtn();
            if (currentApp === "loan") {
                formsRoot().innerHTML = `
                    <div class="decision-form">
                        <h6 class="fw-bold mb-2">🏦 AI LOAN ELIGIBILITY ADVISOR</h6>
                        <div class="row g-2">
                            <div class="col-md-4"><label class="form-label small fw-bold">Monthly Income (₹)</label><input id="p5_income" type="number" class="form-control form-control-sm" value="65000"></div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Credit Score</label><input id="p5_credit" type="number" class="form-control form-control-sm" value="760"></div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Employment</label>
                                <select id="p5_emp" class="form-select form-select-sm"><option>Permanent</option><option>Self-Employed</option><option>Contract</option><option>Temporary</option></select>
                            </div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Existing Loan</label>
                                <select id="p5_existing" class="form-select form-select-sm"><option>No</option><option>Yes</option></select>
                            </div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Experience (Years)</label><input id="p5_exp" type="number" class="form-control form-control-sm" value="5" step="0.5"></div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Loan Amount (₹)</label><input id="p5_loan" type="number" class="form-control form-control-sm" value="800000"></div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Repayment History</label>
                                <select id="p5_repay" class="form-select form-select-sm"><option>Good</option><option>Excellent</option><option>Average</option><option>Poor</option></select>
                            </div>
                        </div>
                        <div class="d-flex gap-2 mt-3">
                            <button type="button" class="btn btn-sm btn-primary-custom" onclick="window.runP5()"><i class="fas fa-search me-1"></i> Analyze</button>
                            <button type="button" class="btn btn-sm btn-outline-danger" onclick="window.resetP5()">🔄 Reset Form</button>
                        </div>
                    </div>`;
            } else if (currentApp === "traffic") {
                formsRoot().innerHTML = `
                    <div class="decision-form">
                        <h6 class="fw-bold mb-2">🚦 AI TRAFFIC SIGNAL DECISION SYSTEM</h6>
                        <div class="row g-2">
                            <div class="col-md-3"><label class="form-label small fw-bold">Lane A Vehicles</label><input id="p5_la" type="number" class="form-control form-control-sm" value="45"></div>
                            <div class="col-md-3"><label class="form-label small fw-bold">Lane B Vehicles</label><input id="p5_lb" type="number" class="form-control form-control-sm" value="12"></div>
                            <div class="col-md-3"><label class="form-label small fw-bold">Lane C Vehicles</label><input id="p5_lc" type="number" class="form-control form-control-sm" value="8"></div>
                            <div class="col-md-3"><label class="form-label small fw-bold">Emergency Vehicle</label>
                                <select id="p5_em" class="form-select form-select-sm"><option>Yes</option><option selected>No</option></select>
                            </div>
                            <div class="col-md-3"><label class="form-label small fw-bold">Emergency Lane</label>
                                <select id="p5_emlane" class="form-select form-select-sm"><option>A</option><option>B</option><option>C</option></select>
                            </div>
                        </div>
                        <div class="d-flex gap-2 mt-3">
                            <button type="button" class="btn btn-sm btn-primary-custom" onclick="window.runP5()"><i class="fas fa-traffic-light me-1"></i> Decide Signals</button>
                            <button type="button" class="btn btn-sm btn-outline-danger" onclick="window.resetP5()">🔄 Reset Form</button>
                        </div>
                    </div>`;
            } else {
                formsRoot().innerHTML = `
                    <div class="decision-form">
                        <h6 class="fw-bold mb-2">🏭 AI MACHINE MAINTENANCE DECISION SYSTEM</h6>
                        <div class="row g-2">
                            <div class="col-md-4"><label class="form-label small fw-bold">Temperature (°C)</label><input id="p5_temp" type="number" class="form-control form-control-sm" value="82"></div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Vibration</label>
                                <select id="p5_vib" class="form-select form-select-sm"><option>High</option><option>Medium</option><option>Low</option></select>
                            </div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Pressure</label>
                                <select id="p5_pres" class="form-select form-select-sm"><option>Normal</option><option>High</option><option>Low</option></select>
                            </div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Cycle Time (sec)</label><input id="p5_cycle" type="number" class="form-control form-control-sm" value="14" step="0.1"></div>
                            <div class="col-md-4"><label class="form-label small fw-bold">Production</label>
                                <select id="p5_prod" class="form-select form-select-sm"><option>Below Target</option><option>On Target</option><option>Above Target</option></select>
                            </div>
                        </div>
                        <div class="d-flex gap-2 mt-3">
                            <button type="button" class="btn btn-sm btn-primary-custom" onclick="window.runP5()"><i class="fas fa-cogs me-1"></i> Assess Machine</button>
                            <button type="button" class="btn btn-sm btn-outline-danger" onclick="window.resetP5()">🔄 Reset Form</button>
                        </div>
                    </div>`;
            }
        }

        window.selectP5App = (app) => {
            currentApp = app;
            renderForm();
            document.getElementById("p5_output_container").innerHTML =
                `<div class="output-empty"><i class="fas fa-brain fa-2x mb-2 d-block" style="color:var(--teal)"></i>Fill the form and click Analyze / Decide.</div>`;
        };

        window.runP5 = async () => {
            let payload = { app: currentApp };
            if (currentApp === "loan") {
                payload = {
                    app: "loan",
                    income: +document.getElementById("p5_income").value,
                    credit_score: +document.getElementById("p5_credit").value,
                    employment: document.getElementById("p5_emp").value,
                    existing_loan: document.getElementById("p5_existing").value,
                    experience: +document.getElementById("p5_exp").value,
                    loan_amount: +document.getElementById("p5_loan").value,
                    repayment_history: document.getElementById("p5_repay").value
                };
            } else if (currentApp === "traffic") {
                payload = {
                    app: "traffic",
                    lane_a: +document.getElementById("p5_la").value,
                    lane_b: +document.getElementById("p5_lb").value,
                    lane_c: +document.getElementById("p5_lc").value,
                    emergency: document.getElementById("p5_em").value,
                    emergency_lane: document.getElementById("p5_emlane").value
                };
            } else {
                payload = {
                    app: "maintenance",
                    temperature: +document.getElementById("p5_temp").value,
                    vibration: document.getElementById("p5_vib").value,
                    pressure: document.getElementById("p5_pres").value,
                    cycle_time: +document.getElementById("p5_cycle").value,
                    production: document.getElementById("p5_prod").value
                };
            }
            const res = await fetch("/api/practical/5/run", {
                method: "POST", headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            renderP5Output(await res.json());
        };

        window.loadExampleP5 = () => {
            window.selectP5App("loan");
            setTimeout(() => window.runP5(), 50);
        };

        window.resetP5 = () => {
            window.selectP5App(currentApp);
        };

        function renderP5Output(data) {
            const container = document.getElementById("p5_output_container");
            let html = "";

            if (data.app === "loan") {
                const p = data.probability || {};
                html = UIHelpers.sceneBanner(5, [
                    { icon: "fa-university", val: data.eligibility, lbl: "Eligibility" },
                    { icon: "fa-percent", val: (p.eligible ?? "—") + "%", lbl: "Eligible" },
                    { icon: "fa-list", val: data.rules_fired_count, lbl: "Rules Fired" }
                ]);
                html += `<div class="search-result-card anim-fade-up">
                    <h5 class="fw-bold mb-3">${data.title}</h5>
                    <div class="row g-2 small mb-3">
                        <div class="col-md-4"><b>Monthly Income</b>: ₹${Number(data.inputs.monthly_income).toLocaleString()}</div>
                        <div class="col-md-4"><b>Credit Score</b>: ${data.inputs.credit_score}</div>
                        <div class="col-md-4"><b>Existing Loan</b>: ${data.inputs.existing_loan}</div>
                        <div class="col-md-4"><b>Employment</b>: ${data.inputs.employment}</div>
                        <div class="col-md-4"><b>Experience</b>: ${data.inputs.experience_years} Years</div>
                        <div class="col-md-4"><b>Requested Loan</b>: ₹${Number(data.inputs.requested_loan).toLocaleString()}</div>
                    </div>
                    <div class="mb-2"><b>AI Assessment — Eligibility:</b> <span class="badge ${data.eligibility==="HIGH"?"bg-success":data.eligibility==="MEDIUM"?"bg-warning text-dark":"bg-danger"}">${data.eligibility}</span></div>
                    <div class="bar-row"><span>Eligible</span><div class="bar-track"><div class="bar-fill cost" style="width:${p.eligible}%"></div></div><b>${p.eligible}%</b></div>
                    <div class="bar-row mb-3"><span>Not Eligible</span><div class="bar-track"><div class="bar-fill nodes" style="width:${p.not_eligible}%"></div></div><b>${p.not_eligible}%</b></div>
                    <div class="mb-2"><b>Important Factors:</b><ul class="mb-1">${(data.important_factors||[]).map(f=>`<li>✓ ${f}</li>`).join("")}</ul>
                    ${(data.risk_factors||[]).length?`<ul>${data.risk_factors.map(f=>`<li>⚠ ${f}</li>`).join("")}</ul>`:""}</div>
                    <p class="mb-2">${data.explanation}</p>
                    <div class="alert alert-warning py-2 small mb-0">${data.ethics_note}</div>
                </div>`;
            } else if (data.app === "traffic") {
                html = UIHelpers.sceneBanner(5, [
                    { icon: "fa-traffic-light", val: "Lane " + data.green_lane, lbl: "GREEN" },
                    { icon: "fa-car", val: data.inputs.lane_a + "/" + data.inputs.lane_b + "/" + data.inputs.lane_c, lbl: "A/B/C" },
                    { icon: "fa-ambulance", val: data.inputs.emergency_vehicle, lbl: "Emergency" }
                ]);
                html += `<div class="search-result-card anim-fade-up">
                    <h5 class="fw-bold mb-3">${data.title}</h5>
                    <div class="traffic-board mb-3">
                        ${(data.dashboard||[]).map(d => `
                            <div class="traffic-lane">
                                <div class="signal-light ${d.signal.toLowerCase()}"></div>
                                <div class="fw-bold">Lane ${d.lane}</div>
                                <div class="small">${d.vehicles} vehicles</div>
                                <div class="badge ${d.signal==="GREEN"?"bg-success":"bg-danger"}">${d.signal}</div>
                            </div>`).join("")}
                    </div>
                    <p><b>Reason:</b> ${data.reason}</p>
                    <div class="small text-muted">Rules fired: ${(data.fired_rules||[]).map(r=>r.id).join(", ")}</div>
                </div>`;
            } else if (data.app === "maintenance") {
                const g = data.gauges || {};
                html = UIHelpers.sceneBanner(5, [
                    { icon: "fa-industry", val: data.risk_level, lbl: "Risk" },
                    { icon: "fa-thermometer-half", val: data.inputs.temperature_c + "°C", lbl: "Temp" },
                    { icon: "fa-wrench", val: data.machine_status, lbl: "Status" }
                ]);
                html += `<div class="search-result-card anim-fade-up">
                    <h5 class="fw-bold mb-3">${data.title}</h5>
                    <div class="row g-3 mb-3">
                        <div class="col-md-4"><div class="gauge"><div class="gauge-fill" style="height:${Math.min(100, (g.temperature/g.temperature_max)*100)}%"></div><span>Temp<br><b>${data.inputs.temperature_c}°C</b></span></div></div>
                        <div class="col-md-4"><div class="gauge vib"><div class="gauge-fill" style="height:${g.vibration_level||50}%"></div><span>Vibration<br><b>${data.inputs.vibration}</b></span></div></div>
                        <div class="col-md-4"><div class="gauge risk"><div class="gauge-fill" style="height:${g.risk||0}%"></div><span>Risk<br><b>${data.risk_score}</b></span></div></div>
                    </div>
                    <p><b>Machine Status:</b> <span class="badge ${data.risk_level==="HIGH"?"bg-danger":data.risk_level==="MEDIUM"?"bg-warning text-dark":"bg-success"}">${data.machine_status}</span></p>
                    <p><b>Risk Level:</b> ${data.risk_level}</p>
                    <p><b>Possible Area:</b> ${data.possible_area}</p>
                    <p><b>Recommended Action:</b> ${data.recommended_action}</p>
                    <p><b>Reasons:</b></p>
                    <ul>${(data.reasons||[]).map(r=>`<li>✓ ${r}</li>`).join("")}</ul>
                    <p class="small text-muted mb-0">${data.explanation}</p>
                </div>`;
            } else {
                // legacy helpdesk fallback
                html = `<pre class="small">${JSON.stringify(data, null, 2)}</pre>`;
            }

            // Fired rules table for all apps
            if (data.fired_rules && data.fired_rules.length && data.app !== "helpdesk") {
                html += `<h6 class="fw-bold mt-3 mb-2">Fired Expert Rules</h6>
                    <div class="table-responsive"><table class="table table-bordered table-custom">
                    <thead><tr><th>ID</th><th>Rule</th><th>Effect</th></tr></thead><tbody>`;
                data.fired_rules.forEach((r, i) => {
                    html += `<tr class="anim-step" style="animation-delay:${i*0.05}s"><td>${r.id}</td><td><small>${r.rule}</small></td><td>${r.effect||""}</td></tr>`;
                });
                html += `</tbody></table></div>`;
            }

            UIHelpers.setOutput(container, html);
        }

        if (formsRoot()) renderForm();
    },

    // ==========================================================================
    // PRACTICAL 6: AI EXAM TIMETABLE GENERATOR (CSP)
    // ==========================================================================
    initPractical_6() {
        let lastData = null;
        let showTrace = false;

        window.runP6 = async () => {
            const maxDay = parseInt(document.getElementById("p6_maxday")?.value || "2", 10);
            const numSubjects = parseInt(document.getElementById("p6_nsubj")?.value || "6", 10);
            const numRooms = parseInt(document.getElementById("p6_nrooms")?.value || "3", 10);
            const numSlots = parseInt(document.getElementById("p6_nslots")?.value || "6", 10);
            const res = await fetch("/api/practical/6/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    problem: "exam_timetable",
                    max_exams_per_day: maxDay,
                    num_subjects: numSubjects,
                    num_rooms: numRooms,
                    num_slots: numSlots,
                })
            });
            lastData = await res.json();
            showTrace = false;
            renderP6Output(lastData);
            return lastData;
        };

        window.showTraceP6 = async () => {
            if (!lastData) {
                await window.runP6();
            }
            showTrace = true;
            renderP6Output(lastData);
            setTimeout(() => {
                const el = document.getElementById("p6_trace_panel");
                if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
            }, 80);
        };

        window.loadExampleP6 = () => {
            const el = document.getElementById("p6_maxday");
            if (el) el.value = 2;
            const ns = document.getElementById("p6_nsubj");
            if (ns) ns.value = "6";
            window.runP6();
        };

        window.resetP6 = () => {
            lastData = null;
            showTrace = false;
            const el = document.getElementById("p6_maxday");
            if (el) el.value = 2;
            document.getElementById("p6_output_container").innerHTML =
                `<div class="output-empty"><i class="fas fa-calendar-alt fa-2x mb-2 d-block" style="color:var(--teal)"></i>Click <b>Generate Timetable</b> to run CSP backtracking.</div>`;
        };

        function renderP6Output(data) {
            const container = document.getElementById("p6_output_container");
            if (!data) return;

            // Legacy map coloring fallback
            if (data.problem === "map_coloring" || (data.regions && !data.timetable)) {
                UIHelpers.setOutput(container, `<pre class="small">${JSON.stringify(data.solution, null, 2)}</pre>`);
                return;
            }

            const st = data.stats || {};
            let html = UIHelpers.sceneBanner(6, [
                { icon: "fa-check-circle", val: data.success ? "YES" : "NO", lbl: "Solution" },
                { icon: "fa-sync", val: st.backtracks ?? data.backtracks ?? 0, lbl: "Backtracks" },
                { icon: "fa-list-ol", val: st.assignments_tried ?? data.assignments ?? 0, lbl: "Tried" },
                { icon: "fa-shield-alt", val: st.constraint_checks ?? "—", lbl: "Checks" }
            ]);

            html += `<div class="search-result-card anim-fade-up mb-3">
                <h5 class="fw-bold mb-3">GENERATED EXAM TIMETABLE</h5>
                <div class="table-responsive">
                    <table class="table table-bordered table-custom">
                        <thead><tr><th>Date</th><th>Time</th><th>Subject</th><th>Room</th><th>Group</th><th>Students</th></tr></thead>
                        <tbody>`;
            (data.timetable || []).forEach((r, i) => {
                html += `<tr class="anim-step" style="animation-delay:${i * 0.05}s">
                    <td><b>${r.day}</b></td><td>${r.time}</td><td>${r.subject}</td>
                    <td>${r.room}</td><td><small>${r.group}</small></td><td>${r.students}</td></tr>`;
            });
            html += `</tbody></table></div>
                <div class="mt-2 ${data.success ? "text-success" : "text-danger"} fw-bold">
                    ${data.success ? "🟢 ALL CONSTRAINTS SATISFIED" : "🔴 " + (data.message || "No solution")}
                </div>
            </div>`;

            html += `<div class="ai-panel mb-3">
                <div class="fw-bold mb-2">CSP SOLVER STATISTICS</div>
                <div class="row g-2 small">
                    <div class="col-md-4"><b>Variables</b>: ${st.variables ?? "—"}</div>
                    <div class="col-md-4"><b>Domain values</b>: ${st.domains ?? "—"}</div>
                    <div class="col-md-4"><b>Assignments Tried</b>: ${st.assignments_tried ?? "—"}</div>
                    <div class="col-md-4"><b>Backtracks</b>: ${st.backtracks ?? "—"}</div>
                    <div class="col-md-4"><b>Constraint Checks</b>: ${st.constraint_checks ?? "—"}</div>
                    <div class="col-md-4"><b>Solution Found</b>: ${st.solution_found ? "YES" : "NO"}</div>
                    <div class="col-md-4"><b>Time</b>: ${data.execution_time_ms} ms</div>
                </div>
            </div>`;

            if (showTrace && data.steps && data.steps.length) {
                html += `<div class="search-result-card" id="p6_trace_panel">
                    <h6 class="fw-bold mb-2">BACKTRACKING TRACE</h6>
                    <p class="small text-muted mb-3">
                        <b>Try</b> → <b>Check consistency</b> → Valid?
                        YES → Continue &nbsp;|&nbsp; NO → Reject / Backtrack
                    </p>
                    <div class="trace-flow" style="max-height:420px;overflow:auto">`;
                data.steps.forEach((s, i) => {
                    const cls = s.action === "ASSIGN" ? "ok" : s.action === "REJECT" ? "bad" : "back";
                    const icon = s.action === "ASSIGN" ? "✓ Consistent" : s.action === "REJECT" ? "✗ Conflict / Rejected" : "↩ Backtracking...";
                    html += `<div class="trace-step ${cls} anim-step" style="animation-delay:${Math.min(i, 25) * 0.03}s">
                        <div class="fw-bold">Step ${s.step}</div>
                        <div>${s.note || (s.action + " " + (s.subject || ""))}</div>
                        <div class="trace-result">${icon}</div>
                        <div class="small text-muted">${s.reason || ""}</div>
                    </div>`;
                });
                html += `</div>
                    <p class="small ${data.success ? "text-success" : "text-danger"} fw-bold mb-0 mt-3">
                        ${data.success ? "✓ Complete solution found" : "✗ Search exhausted without solution"}
                    </p>
                </div>`;
            } else {
                html += `<p class="small text-muted mb-0">Click <b>Show Solving Process</b> to watch ASSIGN / REJECT / BACKTRACK with consistency reasons (e.g. student-group clash on Monday 09:00).</p>`;
            }

            UIHelpers.setOutput(container, html);
        }
    },

    // ==========================================================================
    // PRACTICAL 7: HEALTH RISK BAYESIAN NETWORK
    // ==========================================================================
    initPractical_7() {
        let lastHighRisk = null;
        let showNetwork = false;
        let lastData = null;

        window.selectP7App = (app) => {
            document.getElementById("p7_app").value = app;
            document.querySelectorAll(".p7-app-btn").forEach(b => {
                b.classList.toggle("active", b.dataset.app === app);
            });
            document.getElementById("p7_health_form").classList.toggle("d-none", app !== "health");
            document.getElementById("p7_machine_form").classList.toggle("d-none", app !== "machine");
            lastHighRisk = null;
            lastData = null;
            document.getElementById("p7_output_container").innerHTML =
                `<div class="text-muted text-center py-4">Enter evidence and click <b>Analyze Risk</b>.</div>`;
        };

        function collectPayload(includePrevious) {
            const app = document.getElementById("p7_app").value || "health";
            const payload = { app };
            if (includePrevious && lastHighRisk != null) {
                payload.previous_high_risk = lastHighRisk;
            }
            if (app === "machine") {
                payload.temperature = document.getElementById("p7_temperature").value;
                payload.vibration = document.getElementById("p7_vibration").value;
                payload.pressure = document.getElementById("p7_pressure").value;
                payload.load = document.getElementById("p7_load").value;
                payload.machine_age = document.getElementById("p7_machine_age").value;
            } else {
                payload.age_group = document.getElementById("p7_age_group").value;
                payload.smoking = document.getElementById("p7_smoking").value;
                payload.exercise = document.getElementById("p7_exercise").value;
                payload.blood_pressure = document.getElementById("p7_blood_pressure").value;
                payload.cholesterol = document.getElementById("p7_cholesterol").value;
                payload.family_history = document.getElementById("p7_family_history").value;
                payload.chest_pain = document.getElementById("p7_chest_pain").value;
            }
            return payload;
        }

        async function callArena(includePrevious) {
            const res = await fetch("/api/practical/7/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(collectPayload(includePrevious))
            });
            const data = await res.json();
            if (data.error) {
                UIHelpers.setOutput(document.getElementById("p7_output_container"),
                    `<div class="alert alert-danger">${data.error}</div>`);
                return;
            }
            lastData = data;
            if (data.result && data.result.high_risk != null) {
                lastHighRisk = data.result.high_risk;
            }
            renderP7Output(data);
        }

        window.runP7 = async () => { await callArena(false); };
        window.recalcWhatIfP7 = async () => { await callArena(true); };
        window.loadExampleP7 = () => {
            document.getElementById("p7_app").value = "health";
            window.selectP7App("health");
            document.getElementById("p7_age_group").value = "40-60";
            document.getElementById("p7_smoking").value = "Yes";
            document.getElementById("p7_exercise").value = "Low";
            document.getElementById("p7_blood_pressure").value = "High";
            document.getElementById("p7_cholesterol").value = "High";
            document.getElementById("p7_family_history").value = "Yes";
            document.getElementById("p7_chest_pain").value = "No";
            window.runP7();
        };

        window.toggleNetworkP7 = () => {
            showNetwork = !showNetwork;
            if (lastData) renderP7Output(lastData);
            else {
                document.getElementById("p7_output_container").innerHTML = networkDiagramHtml(
                    document.getElementById("p7_app").value === "machine" ? "machine" : "health"
                );
            }
        };

        window.resetP7 = () => {
            lastHighRisk = null;
            lastData = null;
            showNetwork = false;
            window.selectP7App("health");
            document.getElementById("p7_age_group").value = "40-60";
            document.getElementById("p7_smoking").value = "Yes";
            document.getElementById("p7_exercise").value = "Low";
            document.getElementById("p7_blood_pressure").value = "High";
            document.getElementById("p7_cholesterol").value = "High";
            document.getElementById("p7_family_history").value = "Yes";
            document.getElementById("p7_chest_pain").value = "No";
            document.getElementById("p7_temperature").value = "High";
            document.getElementById("p7_vibration").value = "High";
            document.getElementById("p7_pressure").value = "Normal";
            document.getElementById("p7_load").value = "High";
            document.getElementById("p7_machine_age").value = "Old";
            document.getElementById("p7_output_container").innerHTML =
                `<div class="text-muted text-center py-4">Enter evidence and click <b>Analyze Risk</b>.</div>`;
        };

        function networkDiagramHtml(app) {
            if (app === "machine") {
                return `
                <div class="bn-diagram">
                    <div class="bn-title">Bayesian Network — Machine Failure</div>
                    <pre class="bn-ascii">Temperature ───────┐
                   │
Vibration ─────────┤
                   ▼
Load ──────────► Failure Risk
                   ▲
Machine Age ──────┤
                   │
Pressure ──────────┘</pre>
                    <p class="small text-muted mb-0">Sensor variables are evidence; the network estimates P(Failure Risk | Evidence).</p>
                </div>`;
            }
            return `
                <div class="bn-diagram">
                    <div class="bn-title">Bayesian Network — Health Risk</div>
                    <pre class="bn-ascii">                 Smoking
                    │
                    ▼
Blood Pressure ──► Health Risk ◄── Cholesterol
                    ▲
                    │
             Family History
                    ▲
                    │
                Exercise</pre>
                    <p class="small text-muted mb-0">These variables are evidence. The Bayesian Network uses their relationships to estimate the probability of the target outcome.</p>
                </div>`;
        }

        function barBlocks(pct) {
            const n = Math.max(1, Math.round(pct / 5));
            return "█".repeat(n);
        }

        function renderP7Output(data) {
            const container = document.getElementById("p7_output_container");
            // Legacy weather response
            if (data.app === "weather" || (data.posteriors && data.evidence_probability != null && !data.result)) {
                let html = `<div class="alert alert-primary mb-3 py-2"><b>P(e):</b> ${data.evidence_probability}</div><div class="row g-3">`;
                for (const [varName, info] of Object.entries(data.posteriors || {})) {
                    html += `<div class="col-md-6"><div class="p-3 border rounded"><b>${varName}</b>
                        <div class="progress mt-1" style="height:10px"><div class="progress-bar" style="width:${info.percentage_true}%"></div></div>
                        <small>P(True)=${info.True}</small></div></div>`;
                }
                html += `</div>`;
                UIHelpers.setOutput(container, html);
                return;
            }

            const r = data.result || {};
            const high = r.high_risk ?? 0;
            const low = r.low_risk ?? 0;
            const highLabel = data.app === "machine" ? "HIGH FAILURE RISK" : "HIGH RISK";
            const lowLabel = data.app === "machine" ? "LOW FAILURE RISK" : "LOW RISK";
            const inf = data.inference || {};
            const evidence = inf.evidence_provided || data.evidence || {};
            const evidenceLines = Object.entries(evidence).map(([k, v]) => `${k} = ${v}`).join("\n");

            let html = UIHelpers.sceneBanner(7, [
                { icon: "fa-exclamation-triangle", val: `${high}%`, lbl: highLabel },
                { icon: "fa-shield-alt", val: `${low}%`, lbl: lowLabel },
                { icon: "fa-check-circle", val: "Done", lbl: "Inference" }
            ]);

            html += `
            <div class="alert alert-light border small mb-3">${data.disclaimer || ""}</div>

            <div class="ai-result-box mb-3">
                <div class="ai-result-head">AI RESULT</div>
                <div class="row text-center g-3 mb-2">
                    <div class="col-6">
                        <div class="risk-label high">${highLabel}</div>
                        <div class="risk-pct high">${high}%</div>
                        <div class="risk-blocks high">${barBlocks(high)}</div>
                    </div>
                    <div class="col-6">
                        <div class="risk-label low">${lowLabel}</div>
                        <div class="risk-pct low">${low}%</div>
                        <div class="risk-blocks low">${barBlocks(low)}</div>
                    </div>
                </div>
                <div class="text-center small fw-bold text-success">Bayesian Inference Completed ✓</div>
                ${data.machine_status ? `<div class="text-center mt-2"><span class="badge bg-warning text-dark">⚠ ${data.machine_status}</span></div>` : ""}
            </div>`;

            if (data.what_if) {
                const ch = data.what_if.risk_change;
                const chCls = ch < 0 ? "text-success" : (ch > 0 ? "text-danger" : "text-muted");
                html += `
                <div class="whatif-box mb-3">
                    <div class="fw-bold mb-2">📊 WHAT-IF ANALYSIS</div>
                    <div>Previous Risk : <b>${data.what_if.previous_risk}%</b></div>
                    <div>New Risk &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: <b>${data.what_if.new_risk}%</b></div>
                    <div class="${chCls}">Risk Change &nbsp;&nbsp;: <b>${ch > 0 ? "+" : ""}${ch}%</b></div>
                    <div class="small text-muted mt-1">Changing evidence updates the posterior — that is Bayesian inference.</div>
                </div>`;
            }

            html += `
            <div class="inference-box mb-3">
                <div class="fw-bold mb-2">INFERENCE RESULT</div>
                <div class="small text-muted mb-1">Evidence Provided:</div>
                <pre class="infer-pre">${evidenceLines || "(none)"}</pre>
                <div class="small text-muted mb-1">Query:</div>
                <pre class="infer-pre">${inf.query || data.query || "P(Risk | Evidence)"}</pre>
                <div class="small text-muted mb-1">Result:</div>
                <pre class="infer-pre">P(High Risk | Evidence) = ${inf.p_high_given_e ?? r.p_high}
P(Low Risk | Evidence)  = ${inf.p_low_given_e ?? r.p_low}</pre>
            </div>`;

            if (data.contributing_factors && data.contributing_factors.length) {
                html += `<div class="mb-3"><div class="fw-bold mb-1">Contributing Evidence Factors</div><ul class="small mb-0">`;
                data.contributing_factors.forEach(f => { html += `<li>${f}</li>`; });
                html += `</ul></div>`;
            }

            if (showNetwork) {
                html += networkDiagramHtml(data.app || "health");
            } else {
                html += `<div class="text-center"><button type="button" class="btn btn-sm btn-outline-custom" onclick="window.toggleNetworkP7()">🧠 View Bayesian Network</button></div>`;
            }

            UIHelpers.setOutput(container, html);
        }
    },

    // ==========================================================================
    // PRACTICAL 8: AI IT HELPDESK ANALYZER
    // ==========================================================================
    initPractical_8() {
        const textInput = document.getElementById("p8_ticket_text");
        let lastData = null;

        window.showP8Tab = async (tab) => {
            document.querySelectorAll(".p8-tab-btn").forEach(b => {
                b.classList.toggle("active", b.dataset.tab === tab);
            });
            document.getElementById("p8_tab_ticket")?.classList.toggle("d-none", tab !== "ticket");
            document.getElementById("p8_tab_history")?.classList.toggle("d-none", tab !== "history");
            document.getElementById("p8_tab_ethics")?.classList.toggle("d-none", tab !== "ethics");
            if (tab === "history") renderHistory(lastData?.history);
            if (tab === "ethics") await loadEthics();
        };

        async function loadEthics() {
            const box = document.getElementById("p8_ethics_body");
            if (!box) return;
            const res = await fetch("/api/practical/8/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ action: "ethics" })
            });
            const data = await res.json();
            let html = "";
            (data.sections || []).forEach(sec => {
                html += `<div class="ethics-card mb-2"><b>${sec.title}</b><ul class="mb-0 ps-3">`;
                (sec.points || []).forEach(p => { html += `<li>${p}</li>`; });
                html += `</ul></div>`;
            });
            box.innerHTML = html || "Ethics guidelines unavailable.";
        }

        function renderHistory(history) {
            const box = document.getElementById("p8_history_list");
            if (!box) return;
            const rows = history || lastData?.history || [];
            if (!rows.length) {
                box.innerHTML = `<span class="text-muted">No tickets yet — analyze a ticket first.</span>`;
                return;
            }
            box.innerHTML = rows.map(h => `
                <div class="hist-row">
                    <b>#${h.id}</b> ${h.text}<br>
                    <span class="badge bg-primary">${h.category}</span>
                    <span class="badge bg-secondary">${h.priority}</span>
                    <span class="text-muted">${h.confidence}%</span>
                </div>`).join("");
        }

        window.runP8 = async () => {
            const ticketText = textInput.value;
            const res = await fetch("/api/practical/8/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ ticket: ticketText })
            });
            const data = await res.json();
            if (data.error) {
                UIHelpers.setOutput(document.getElementById("p8_output_container"),
                    `<div class="alert alert-danger">${data.error}</div>`);
                return;
            }
            lastData = data;
            window.showP8Tab("ticket");
            renderP8Output(data);
        };

        window.setP8Preset = (presetText) => {
            textInput.value = presetText;
            window.runP8();
        };

        window.loadExampleP8 = () => {
            textInput.value = "My laptop is not connecting to the office Wi-Fi. Contact: student@college.edu";
            window.runP8();
        };

        window.resetP8 = () => {
            textInput.value = "";
            lastData = null;
            document.getElementById("p8_output_container").innerHTML =
                `<div class="text-muted text-center py-4">Enter an IT problem and click <b>Analyze Ticket</b>.</div>`;
        };

        window.submitP8Correction = async () => {
            if (!lastData) return;
            const actual = document.getElementById("p8_actual_cat")?.value;
            const res = await fetch("/api/practical/8/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    action: "correct",
                    ticket: lastData.sanitized_text || lastData.input_text,
                    predicted_category: lastData.predicted_category,
                    actual_category: actual,
                })
            });
            const data = await res.json();
            const msg = document.getElementById("p8_feedback_msg");
            if (msg) {
                msg.innerHTML = data.ok
                    ? `<span class="text-success">✓ Feedback Recorded — human-in-the-loop correction saved.</span>`
                    : `<span class="text-danger">${data.error || "Failed"}</span>`;
            }
        };

        function priorityClass(p) {
            const u = (p || "").toUpperCase();
            if (u === "CRITICAL" || u === "HIGH") return "prio-high";
            if (u === "MEDIUM") return "prio-med";
            return "prio-low";
        }

        function renderP8Output(data) {
            const container = document.getElementById("p8_output_container");
            const audit = data.ethics_audit || {};
            const cats = data.categories || ["Network", "Printer", "Software", "Server", "Account", "Other"];
            const terms = (data.detected_terms || (data.explainable_words || []).map(w => w.word)).slice(0, 6);

            let bars = "";
            (data.class_breakdown || []).forEach(c => {
                bars += `
                <div class="conf-row">
                    <span class="conf-lbl">${c.label || c.category}</span>
                    <div class="conf-track"><div class="conf-fill" style="width:${c.probability}%"></div></div>
                    <span class="conf-pct">${c.probability}%</span>
                </div>`;
            });

            let html = UIHelpers.sceneBanner(8, [
                { icon: "fa-tag", val: data.category_label || data.predicted_category, lbl: "Category" },
                { icon: "fa-exclamation", val: data.priority || "-", lbl: "Priority" },
                { icon: "fa-percentage", val: `${data.confidence}%`, lbl: "Confidence" }
            ]);

            html += `
            <div class="ai-result-box mb-3">
                <div class="ai-result-head">AI RESULT</div>
                <div class="helpdesk-grid">
                    <div><span class="hd-k">Category</span><span class="hd-v">${data.category_label || data.predicted_category}</span></div>
                    <div><span class="hd-k">Priority</span><span class="hd-v ${priorityClass(data.priority)}">${(data.priority || "").toUpperCase()}</span></div>
                    <div><span class="hd-k">Department</span><span class="hd-v">${data.department || "-"}</span></div>
                    <div><span class="hd-k">Confidence</span><span class="hd-v">${data.confidence}%</span></div>
                </div>
                <div class="small text-muted mt-2"><b>Sanitized input:</b> ${data.sanitized_text || ""}</div>
            </div>

            <div class="inference-box mb-3">
                <div class="fw-bold mb-2">WHY THIS PREDICTION?</div>
                <div class="mb-2">${terms.map(t => `<span class="term-chip">✓ ${t}</span>`).join(" ")}</div>
                <p class="small mb-0">${data.explanation || (audit.explainability && audit.explainability.details) || ""}</p>
            </div>

            <div class="inference-box mb-3">
                <div class="fw-bold mb-2">AI CONFIDENCE</div>
                ${bars}
            </div>

            <div class="whatif-box mb-3">
                <div class="fw-bold mb-2">CORRECT AI (Human-in-the-Loop)</div>
                <p class="small text-muted">If the prediction is wrong, select the actual category and submit feedback.</p>
                <div class="d-flex flex-wrap gap-2 align-items-end">
                    <div>
                        <label class="form-label small fw-bold mb-0">Actual Category</label>
                        <select id="p8_actual_cat" class="form-select form-select-sm">
                            ${cats.map(c => `<option value="${c}" ${c === data.predicted_category ? "selected" : ""}>${c}</option>`).join("")}
                        </select>
                    </div>
                    <button type="button" class="btn btn-sm btn-primary-custom" onclick="window.submitP8Correction()">Submit Correction</button>
                </div>
                <div id="p8_feedback_msg" class="small mt-2"></div>
            </div>

            <div class="ethics-mini mb-2">
                <div class="fw-bold mb-1">Ethics Snapshot</div>
                <div class="small"><b>Privacy:</b> ${(audit.privacy && audit.privacy.details) || ""}</div>
                <div class="small"><b>Bias:</b> ${(audit.bias && audit.bias.details) || (audit.fairness_bias && audit.fairness_bias.details) || ""}</div>
                <div class="small"><b>Oversight:</b>
                    <span class="badge ${(audit.human_oversight && audit.human_oversight.required) ? "bg-warning text-dark" : "bg-success"}">
                        ${(audit.human_oversight && audit.human_oversight.action) || "OK"}
                    </span>
                </div>
            </div>`;

            UIHelpers.setOutput(container, html);
            renderHistory(data.history);
        }
    },

    // ==========================================================================
    // PRACTICAL 9: AI WAREHOUSE ROBOT PLANNER (STRIPS + GOAL-STACK)
    // ==========================================================================
    initPractical_9() {
        let lastData = null;
        let frameIdx = 0;
        let timer = null;
        let paused = false;

        function collectPayload() {
            const mode = document.getElementById("p9_problem_type")?.value || "warehouse_grid";
            if (mode === "blocks_world") {
                return { problem: "blocks_world" };
            }
            return {
                problem: "warehouse_grid",
                rows: parseInt(document.getElementById("p9_rows")?.value || "7", 10),
                cols: parseInt(document.getElementById("p9_cols")?.value || "7", 10),
                robot_start: document.getElementById("p9_robot")?.value || "(1,1)",
                package: document.getElementById("p9_package")?.value || "(2,5)",
                delivery: document.getElementById("p9_delivery")?.value || "(6,6)",
                obstacles: document.getElementById("p9_obstacles")?.value || "(2,2), (3,2), (4,2), (4,3)",
                goal: document.getElementById("p9_goal")?.value || "deliver_return",
            };
        }

        window.runP9 = async () => {
            stopExec();
            const res = await fetch("/api/practical/9/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(collectPayload())
            });
            lastData = await res.json();
            frameIdx = 0;
            renderP9Output(lastData, 0);
        };

        window.loadExampleP9 = () => {
            const set = (id, v) => { const el = document.getElementById(id); if (el) el.value = v; };
            set("p9_problem_type", "warehouse_grid");
            set("p9_rows", "7"); set("p9_cols", "7");
            set("p9_robot", "(1,1)"); set("p9_package", "(2,5)");
            set("p9_delivery", "(6,6)");
            set("p9_obstacles", "(2,2), (3,2), (4,2), (4,3)");
            set("p9_goal", "deliver_return");
            window.runP9();
        };

        window.resetP9 = () => {
            stopExec();
            lastData = null;
            frameIdx = 0;
            window.loadExampleP9();
        };

        function stopExec() {
            if (timer) { clearInterval(timer); timer = null; }
            paused = false;
        }

        window.executeP9 = async () => {
            if (!lastData || !lastData.frames) {
                await window.runP9();
            }
            if (!lastData || !lastData.frames || !lastData.frames.length) return;
            stopExec();
            paused = false;
            frameIdx = 0;
            timer = setInterval(() => {
                if (paused) return;
                frameIdx += 1;
                if (frameIdx >= lastData.frames.length) {
                    stopExec();
                    frameIdx = lastData.frames.length - 1;
                }
                renderP9Output(lastData, frameIdx);
            }, 450);
            renderP9Output(lastData, 0);
        };

        window.pauseP9 = () => { paused = !paused; };
        window.nextStepP9 = () => {
            if (!lastData || !lastData.frames) return;
            stopExec();
            frameIdx = Math.min(frameIdx + 1, lastData.frames.length - 1);
            renderP9Output(lastData, frameIdx);
        };

        function renderGrid(data, frame) {
            const g = data.grid || data.config || {};
            const rows = g.rows || 7, cols = g.cols || 7;
            const obstacles = new Set((g.obstacles || []).map(o => `${o[0]},${o[1]}`));
            const delivery = g.delivery || [6, 6];
            const robot = frame ? frame.robot : (g.robot || g.robot_start || [1, 1]);
            const pkg = frame ? frame.package : (g.package || [2, 5]);
            const holding = frame ? frame.holding : false;
            const delivered = frame ? frame.delivered : false;

            let html = `<div class="wh-grid" style="grid-template-columns: repeat(${cols + 1}, 36px);">`;
            html += `<div class="wh-corner"></div>`;
            for (let c = 1; c <= cols; c++) html += `<div class="wh-head">${c}</div>`;
            for (let r = 1; r <= rows; r++) {
                html += `<div class="wh-head">${r}</div>`;
                for (let c = 1; c <= cols; c++) {
                    const key = `${r},${c}`;
                    let cls = "wh-cell";
                    let content = "";
                    if (obstacles.has(key)) { cls += " obs"; content = "🚧"; }
                    else if (r === delivery[0] && c === delivery[1]) { cls += " deliv"; content = "🎯"; }
                    if (pkg && r === pkg[0] && c === pkg[1] && !holding && !delivered) {
                        content = (content === "🎯" ? "🎯📦" : "📦");
                        cls += " pkg";
                    }
                    if (delivered && r === delivery[0] && c === delivery[1]) {
                        content = "🎯📦";
                    }
                    if (robot && r === robot[0] && c === robot[1]) {
                        content = holding ? "🤖📦" : "🤖";
                        cls += " robot";
                    }
                    html += `<div class="${cls}">${content}</div>`;
                }
            }
            html += `</div>`;
            return html;
        }

        function renderP9Output(data, fIdx) {
            const container = document.getElementById("p9_output_container");
            if (!data) return;

            // Legacy blocks / named warehouse
            if (data.problem_type === "blocks_world" || (data.trace && !data.frames)) {
                let html = UIHelpers.sceneBanner(9, [
                    { icon: "fa-list-ol", val: data.plan_length || 0, lbl: "Actions" },
                    { icon: "fa-check", val: data.success ? "Yes" : "No", lbl: "Success" }
                ]);
                html += `<div class="alert alert-success py-2"><b>${data.title}</b> · ${data.plan_length} actions · ${data.execution_time_ms} ms</div>`;
                (data.trace || []).forEach(st => {
                    if (st.step === 0) return;
                    html += `<div class="p-2 mb-2 border rounded small"><b>Step ${st.step}: ${st.action}</b>
                        <div>Pre: ${(st.preconditions||[]).join(", ")} | Add: ${(st.add_effects||[]).join(", ")} | Del: ${(st.del_effects||[]).join(", ")}</div></div>`;
                });
                UIHelpers.setOutput(container, html);
                return;
            }

            if (!data.success) {
                UIHelpers.setOutput(container, `<div class="alert alert-danger">${data.error || "Planning failed"}</div>${renderGrid(data, null)}`);
                return;
            }

            const frames = data.frames || [];
            const frame = frames[Math.min(fIdx || 0, frames.length - 1)] || frames[0];
            const stats = data.statistics || {};

            let html = UIHelpers.sceneBanner(9, [
                { icon: "fa-list-ol", val: data.plan_length || 0, lbl: "Actions" },
                { icon: "fa-box", val: frame?.package_status || "-", lbl: "Package" },
                { icon: "fa-percentage", val: `${frame?.progress || 0}%`, lbl: "Progress" }
            ]);

            html += `
            <div class="row g-3 mb-3">
                <div class="col-lg-7">
                    <div class="fw-bold mb-2">AI WAREHOUSE MAP</div>
                    ${renderGrid(data, frame)}
                    <div class="small text-muted mt-2">🤖 Robot · 📦 Package · 🎯 Delivery · 🚧 Obstacle</div>
                </div>
                <div class="col-lg-5">
                    <div class="exec-panel mb-3">
                        <div class="fw-bold mb-2">ROBOT EXECUTION</div>
                        <div class="small text-muted">Current Operation</div>
                        <div class="fs-5 fw-bold mb-2">${frame?.action || "—"}</div>
                        <div class="small mb-1">Progress</div>
                        <div class="progress mb-2" style="height:12px"><div class="progress-bar bg-success" style="width:${frame?.progress||0}%"></div></div>
                        <div class="small">Robot Status: <b>${frame?.status || "READY"}</b></div>
                        <div class="small">Package Status: <b>${frame?.package_status || "WAITING"}</b></div>
                        <div class="mt-2 d-flex flex-wrap gap-2">
                            <button type="button" class="btn btn-sm btn-outline-custom" onclick="window.pauseP9()">⏸ Pause</button>
                            <button type="button" class="btn btn-sm btn-outline-custom" onclick="window.nextStepP9()">⏩ Next</button>
                            <button type="button" class="btn btn-sm btn-outline-custom" onclick="window.executeP9()">▶ Execute</button>
                        </div>
                    </div>
                    <div class="stats-panel">
                        <div class="fw-bold mb-2">PLANNING STATISTICS</div>
                        <div class="small">Initial Position : ${stats.initial_position || "-"}</div>
                        <div class="small">Package Position : ${stats.package_position || "-"}</div>
                        <div class="small">Delivery Position: ${stats.delivery_position || "-"}</div>
                        <div class="small">Obstacles : ${stats.obstacles ?? "-"}</div>
                        <div class="small">Total Actions : ${stats.total_actions ?? "-"}</div>
                        <div class="small">Movement / Pick / Deliver : ${stats.movement_actions}/${stats.pick_operations}/${stats.deliver_operations}</div>
                        <div class="small">Backtracking : ${stats.backtracking ?? 0}</div>
                        <div class="small fw-bold text-success">Goal Status : ✓ ${stats.goal_status || "ACHIEVED"}</div>
                    </div>
                </div>
            </div>

            <div class="row g-3 mb-3">
                <div class="col-md-6">
                    <div class="inference-box">
                        <div class="fw-bold mb-2">GENERATED AI PLAN</div>
                        <ol class="small mb-2 ps-3">
                            ${(data.plan || []).map(p => `<li>${p}</li>`).join("")}
                        </ol>
                        <div class="text-success small fw-bold">✓ PACKAGE DELIVERED · ✓ ROBOT RETURNED (if selected)</div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="inference-box">
                        <div class="fw-bold mb-2">🔍 AI PLANNING TRACE (Goal-Stack)</div>
                        ${(data.planning_trace || []).map(t => `
                            <div class="trace-mini"><b>Step ${t.step}</b> — ${t.title}<br><span class="text-muted">${t.detail}</span></div>
                        `).join("")}
                        ${(data.goal_stack || []).length ? `<div class="mt-2 small"><b>Goal Stack:</b> ${(data.goal_stack||[]).join(" → ")}</div>` : ""}
                    </div>
                </div>
            </div>

            <div class="inference-box">
                <div class="fw-bold mb-2">STRIPS Action Details</div>
                <div class="row g-2">
                    ${Object.entries(data.strips_templates || {}).map(([k, v]) => `
                        <div class="col-md-4">
                            <div class="strips-card">
                                <b>${k}</b>
                                <div class="small mt-1"><u>Preconditions</u><br>${(v.preconditions||[]).join("<br>")}</div>
                                <div class="small mt-1 text-success"><u>Add</u><br>${(v.add||[]).join("<br>")}</div>
                                <div class="small mt-1 text-danger"><u>Delete</u><br>${(v.delete||[]).join("<br>")}</div>
                            </div>
                        </div>
                    `).join("")}
                </div>
            </div>`;

            UIHelpers.setOutput(container, html);
        }
    },

    // ==========================================================================
    // PRACTICAL 10: VALUE ITERATION MDP
    // ==========================================================================
    initPractical_10() {
        const cropEl = document.getElementById("p10_crop");
        const moistEl = document.getElementById("p10_moisture");
        const moistValEl = document.getElementById("p10_moisture_val");
        const tempEl = document.getElementById("p10_temp");
        const rainEl = document.getElementById("p10_rain");
        const waterAvailEl = document.getElementById("p10_water_avail");
        const stageEl = document.getElementById("p10_stage");
        const gammaEl = document.getElementById("p10_gamma");
        const livingEl = document.getElementById("p10_living");

        window.updateMoistureLabel = (val) => {
            const v = parseFloat(val);
            let cat = "Optimal";
            let color = "bg-success";
            if (v < 25) { cat = "Very Dry"; color = "bg-danger"; }
            else if (v < 45) { cat = "Dry"; color = "bg-warning text-dark"; }
            else if (v < 68) { cat = "Optimal"; color = "bg-success"; }
            else if (v < 85) { cat = "Wet"; color = "bg-info text-dark"; }
            else { cat = "Waterlogged"; color = "bg-primary"; }

            if (moistValEl) {
                moistValEl.className = `badge ${color}`;
                moistValEl.innerText = `${v}% (${cat})`;
            }
        };

        window.loadP10Scenario = (scenarioNum) => {
            if (scenarioNum === 1) {
                // Dry soil + Rain Expected -> Save water, AI recommends No/Low irrigation
                if (cropEl) cropEl.value = "Cotton";
                if (moistEl) { moistEl.value = 25; window.updateMoistureLabel(25); }
                if (tempEl) tempEl.value = "35";
                if (rainEl) rainEl.value = "Rain expected";
                if (waterAvailEl) waterAvailEl.value = "Medium";
                if (stageEl) stageEl.value = "Flowering";
            } else if (scenarioNum === 2) {
                // Dry soil + Scorching Heat & No Rain -> Needs High/Med Irrigation
                if (cropEl) cropEl.value = "Cotton";
                if (moistEl) { moistEl.value = 25; window.updateMoistureLabel(25); }
                if (tempEl) tempEl.value = "45";
                if (rainEl) rainEl.value = "No rain expected";
                if (waterAvailEl) waterAvailEl.value = "Medium";
                if (stageEl) stageEl.value = "Flowering";
            } else if (scenarioNum === 3) {
                // Low water scarcity -> Conservative water-saving policy
                if (cropEl) cropEl.value = "Groundnut";
                if (moistEl) { moistEl.value = 25; window.updateMoistureLabel(25); }
                if (tempEl) tempEl.value = "30";
                if (rainEl) rainEl.value = "No rain expected";
                if (waterAvailEl) waterAvailEl.value = "Low";
                if (stageEl) stageEl.value = "Vegetative";
            }
            window.runP10();
        };

        window.runP10 = async () => {
            const crop_type = cropEl ? cropEl.value : "Cotton";
            const soil_moisture = moistEl ? parseFloat(moistEl.value) : 25.0;
            const temperature = tempEl ? parseFloat(tempEl.value) : 35.0;
            const rain_forecast = rainEl ? rainEl.value : "No rain expected";
            const water_availability = waterAvailEl ? waterAvailEl.value : "Medium";
            const crop_stage = stageEl ? stageEl.value : "Flowering";
            const gamma = gammaEl ? parseFloat(gammaEl.value) : 0.90;
            const livingReward = livingEl ? parseFloat(livingEl.value) : -0.04;

            const res = await fetch("/api/practical/10/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    crop_type,
                    soil_moisture,
                    temperature,
                    rain_forecast,
                    water_availability,
                    crop_stage,
                    gamma,
                    living_reward: livingReward,
                    mode: "smart_irrigation"
                })
            });
            const data = await res.json();
            renderP10Output(data);
        };

        window.loadExampleP10 = () => {
            window.loadP10Scenario(1);
        };

        window.resetP10 = () => {
            if (cropEl) cropEl.value = "Cotton";
            if (moistEl) { moistEl.value = 25; window.updateMoistureLabel(25); }
            if (tempEl) tempEl.value = "35";
            if (rainEl) rainEl.value = "No rain expected";
            if (waterAvailEl) waterAvailEl.value = "Medium";
            if (stageEl) stageEl.value = "Flowering";
            if (gammaEl) gammaEl.value = 0.9;
            if (livingEl) livingEl.value = -0.04;
            const container = document.getElementById("p10_output_container");
            if (container) {
                container.innerHTML = `
                    <div class="output-empty">
                        <i class="fas fa-seedling fa-2x mb-2 d-block" style="color:var(--teal)"></i>
                        Configure farming conditions above and click <b>Analyze Conditions & Run Value Iteration</b>.
                    </div>`;
            }
        };

        function renderP10Output(data) {
            const container = document.getElementById("p10_output_container");
            if (!container) return;

            const isSmart = data.mode === "smart_irrigation";
            if (!isSmart) {
                // Fallback for legacy grid world if called
                const values = data.final_values || [];
                const policy = data.final_policy || [];
                let html = `<div class="alert alert-info py-2 mb-3">Converged at Iteration: ${data.converged_iteration}</div>`;
                UIHelpers.setOutput(container, html);
                return;
            }

            const currentCoord = data.current_state_coords || [1, 0];
            const recom = data.recommended_action || "Low Irrigation";
            const recomShort = data.recommended_action_short || "Low";
            const pump = data.pump_status || "OFF";
            const waterL = data.irrigation_volume_liters ?? 0;
            const expVal = data.expected_state_value ?? 0.0;
            const waterSavedL = data.water_saved_liters ?? 0;
            const waterSavedPct = data.water_saved_pct ?? 0;
            const elecSaved = data.electricity_saved_kwh ?? 0.0;
            const qList = data.action_comparison || [];
            const policyGrid = data.policy_grid || [];
            const valueGrid = data.value_grid || [];
            const moistureLabels = data.moisture_labels || ["Very Dry", "Dry", "Optimal", "Wet", "Waterlogged"];
            const rainLabels = data.rain_labels || ["No Rain", "Rain Expected"];

            const isNone = recom.toLowerCase().includes("no irrigation");
            const cardTheme = isNone ? "recom-none" : (waterL >= 30 ? "recom-alert" : "");
            const icon = isNone ? "fa-umbrella" : (waterL <= 10 ? "fa-tint" : (waterL <= 20 ? "fa-water" : "fa-fill-drip"));

            const rainStr = String(data.rain_forecast || "").toLowerCase();
            const isRainExpected = (rainStr.includes("rain expected") && !rainStr.includes("no rain")) || (["rain", "yes", "true"].includes(rainStr));
            const isScorching = !isRainExpected && (data.temperature >= 35);
            const skyClass = isRainExpected ? "sky-rainy" : (isScorching ? "sky-scorching" : "sky-sunny");

            let cropEmoji = "🌿";
            let cropDetail = "Cotton Bolls";
            if (data.crop_type === "Cotton") {
                cropEmoji = "🌿☁️";
                cropDetail = "Gossypium · White Cotton Bolls";
            } else if (data.crop_type === "Groundnut") {
                cropEmoji = "🥜🌱";
                cropDetail = "Arachis hypogaea · Subterranean Pods";
            } else if (data.crop_type === "Wheat") {
                cropEmoji = "🌾✨";
                cropDetail = "Triticum · Golden Rabi Wheat Ears";
            }

            let tankFillPct = 60;
            let tankBadgeColor = "text-primary";
            if (data.water_availability === "Low") {
                tankFillPct = 25;
                tankBadgeColor = "text-danger";
            } else if (data.water_availability === "High") {
                tankFillPct = 90;
                tankBadgeColor = "text-success";
            }

            const isPumpOn = pump === "ON" || waterL > 0;

            let soilColor = "#15803d";
            let soilBadgeClass = "bg-success";
            if (data.soil_moisture < 20) {
                soilColor = "#b45309";
                soilBadgeClass = "bg-danger";
            } else if (data.soil_moisture < 35) {
                soilColor = "#d97706";
                soilBadgeClass = "bg-warning text-dark";
            } else if (data.soil_moisture > 75) {
                soilColor = "#0369a1";
                soilBadgeClass = "bg-primary";
            }

            const history = data.history || [];
            const totalIters = history.length > 0 ? history.length : (data.converged_iteration || 25);

            let html = UIHelpers.sceneBanner(10, [
                { icon: "fa-seedling", val: `${data.crop_type} (${data.crop_stage})`, lbl: "Crop" },
                { icon: "fa-tint", val: `${data.soil_moisture}% (${data.current_moisture_level})`, lbl: "Moisture" },
                { icon: "fa-cloud-rain", val: data.rain_forecast, lbl: "Forecast" },
                { icon: "fa-bolt", val: `${data.converged_iteration} iters`, lbl: "MDP Converged" }
            ]);

            html += `
            <div class="irrigation-dashboard anim-fade-up">
                <!-- Hero Recommender Card -->
                <div class="recommendation-card ${cardTheme} mb-4">
                    <div class="d-flex flex-wrap align-items-center justify-content-between gap-3">
                        <div class="d-flex align-items-center gap-3">
                            <div class="bg-white p-3 rounded-circle border shadow-sm text-center" style="width:65px;height:65px;display:grid;place-content:center;">
                                <i class="fas ${icon} fa-2x text-success"></i>
                            </div>
                            <div>
                                <span class="badge bg-success-subtle text-success border border-success mb-1">
                                    <i class="fas fa-check-circle me-1"></i>RECOMMENDED VALUE ITERATION POLICY
                                </span>
                                <h3 class="fw-bold mb-0 text-dark">${recom}</h3>
                                <div class="text-secondary small mt-1">
                                    <i class="fas fa-power-off me-1"></i><b>Pump Status:</b> ${pump} &nbsp;|&nbsp; 
                                    <i class="fas fa-faucet me-1"></i><b>Water Volume:</b> ${waterL} Litres/m² &nbsp;|&nbsp;
                                    <i class="fas fa-chart-line me-1"></i><b>Expected State Value V*(s):</b> +${expVal}
                                </div>
                            </div>
                        </div>
                        <div class="text-end">
                            <div class="savings-metric-badge d-inline-block text-center">
                                <div class="fs-5 fw-bold text-success"><i class="fas fa-hand-holding-water me-1"></i>${waterSavedPct}% Saved</div>
                                <div style="font-size:0.75rem;">${waterSavedL}L Water & ${elecSaved} kWh Electricity</div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- ANIMATED SMART IRRIGATION FIELD SIMULATION STAGE -->
                <div class="farm-field-stage mb-4">
                    <!-- Sky & Atmospheric Simulation Layer -->
                    <div class="sky-weather-layer ${skyClass}">
                        <div>
                            <div class="weather-hud-badge mb-1">
                                <i class="fas ${isRainExpected ? 'fa-cloud-showers-heavy text-info' : (isScorching ? 'fa-fire text-danger' : 'fa-sun text-warning')} me-1"></i>
                                <b>${isRainExpected ? 'Rain Forecast: 85% Probability Tomorrow' : (isScorching ? data.temperature + '°C Scorching Heat Wave' : data.temperature + '°C Clear Sunny Sky')}</b>
                            </div>
                            <div class="badge bg-dark-subtle text-dark border" style="font-size:0.72rem;">
                                Evapotranspiration: ${Math.round((data.temperature / 50) * 100)}% · Crop Stage: ${data.crop_stage}
                            </div>
                        </div>

                        ${isRainExpected ? `
                            <div class="cloud-group">
                                <i class="fas fa-cloud-showers-heavy fa-3x cloud-bubble"></i>
                            </div>
                            <div class="rain-canvas">
                                <span class="rain-streak" style="left:10%; animation-delay:0.1s;"></span>
                                <span class="rain-streak" style="left:24%; animation-delay:0.35s;"></span>
                                <span class="rain-streak" style="left:38%; animation-delay:0.2s;"></span>
                                <span class="rain-streak" style="left:52%; animation-delay:0.5s;"></span>
                                <span class="rain-streak" style="left:66%; animation-delay:0.15s;"></span>
                                <span class="rain-streak" style="left:80%; animation-delay:0.4s;"></span>
                                <span class="rain-streak" style="left:92%; animation-delay:0.25s;"></span>
                            </div>
                        ` : (isScorching ? `
                            <div class="sun-element scorching-sun" title="Scorching Heat Wave"></div>
                        ` : `
                            <div class="sun-element" title="Mild Sunny Weather"></div>
                        `)}
                    </div>

                    <!-- Ground & Agricultural Apparatus Zone -->
                    <div class="farm-ground-zone">
                        <div class="farm-apparatus-grid">
                            <!-- Borewell Reservoir & Electric Pump Motor -->
                            <div class="station-card">
                                <div class="d-flex justify-content-between align-items-center mb-1">
                                    <span class="small fw-bold text-secondary"><i class="fas fa-database me-1"></i>Borewell Tank</span>
                                    <span class="badge ${tankBadgeColor} bg-light border">${data.water_availability} Availability</span>
                                </div>
                                <div class="tank-water-mini">
                                    <div class="tank-mini-fill" style="height:${tankFillPct}%;"></div>
                                    <div class="position-absolute inset-0 w-100 h-100 d-flex align-items-center justify-content-center fw-bold" style="font-size:0.75rem; color:#0f172a; text-shadow:0 1px 2px #fff;">
                                        ${tankFillPct}% Water Stored
                                    </div>
                                </div>
                                <div class="pump-housing">
                                    <i class="fas fa-fan pump-impeller-icon ${isPumpOn ? 'spinning' : ''}"></i>
                                    <div class="flex-grow-1" style="font-size:0.75rem;">
                                        <div class="fw-bold d-flex align-items-center justify-content-between">
                                            <span>Pump: ${pump}</span>
                                            <span class="pump-led ${isPumpOn ? 'led-on' : 'led-off'}"></span>
                                        </div>
                                        <small class="text-white-50">${isPumpOn ? `${waterL} L/m² Flowing` : '0 L/m² Standby (OFF)'}</small>
                                    </div>
                                </div>
                            </div>

                            <!-- Drip Irrigation Network & Crop Row -->
                            <div class="drip-field-unit">
                                <div class="d-flex justify-content-between align-items-center">
                                    <span class="small fw-bold text-success"><i class="fas fa-faucet me-1"></i>Drip Irrigation Network</span>
                                    <span class="badge ${isPumpOn ? 'bg-success-subtle text-success border border-success' : 'bg-secondary-subtle text-secondary'}" style="font-size:0.7rem;">
                                        ${isPumpOn ? '<i class="fas fa-tint me-1"></i>DRIP ACTIVE' : '<i class="fas fa-power-off me-1"></i>VALVES CLOSED'}
                                    </span>
                                </div>
                                
                                <!-- Drip Pipe Line with Fluid Motion Animation -->
                                <div class="drip-pipe-line">
                                    <div class="pipe-flow-water ${isPumpOn ? 'active-flow' : ''}"></div>
                                </div>
                                
                                <!-- Drip Emitter Nozzles with Animated Droplets -->
                                <div class="drip-emitters-row">
                                    <div class="drip-nozzle"><span class="droplet-particle ${isPumpOn ? 'dripping' : ''}" style="animation-delay:0.1s;"></span></div>
                                    <div class="drip-nozzle"><span class="droplet-particle ${isPumpOn ? 'dripping' : ''}" style="animation-delay:0.35s;"></span></div>
                                    <div class="drip-nozzle"><span class="droplet-particle ${isPumpOn ? 'dripping' : ''}" style="animation-delay:0.2s;"></span></div>
                                    <div class="drip-nozzle"><span class="droplet-particle ${isPumpOn ? 'dripping' : ''}" style="animation-delay:0.45s;"></span></div>
                                </div>

                                <!-- Agricultural Crop Row -->
                                <div class="crop-row-plants">
                                    <div class="crop-plant-item swaying" style="animation-delay:0.1s;">
                                        <span class="crop-avatar-icon">${cropEmoji}</span>
                                        <small class="fw-bold text-dark mt-1" style="font-size:0.7rem;">${data.crop_type}</small>
                                    </div>
                                    <div class="crop-plant-item swaying" style="animation-delay:0.4s;">
                                        <span class="crop-avatar-icon">${cropEmoji}</span>
                                        <small class="badge bg-light text-success border py-0 px-1" style="font-size:0.65rem;">${data.crop_stage}</small>
                                    </div>
                                    <div class="crop-plant-item swaying" style="animation-delay:0.25s;">
                                        <span class="crop-avatar-icon">${cropEmoji}</span>
                                        <small class="fw-bold text-dark mt-1" style="font-size:0.7rem;">${data.crop_type}</small>
                                    </div>
                                </div>
                                <div style="height:4px; background:#65a30d; border-radius:2px;"></div>
                            </div>

                            <!-- Soil Strata Cross-Section & Sensor Probe -->
                            <div class="soil-cross-section">
                                <div class="d-flex justify-content-between align-items-center mb-1">
                                    <span class="small fw-bold text-secondary"><i class="fas fa-layer-group me-1"></i>Soil Root Zone</span>
                                    <span class="badge ${soilBadgeClass}" style="font-size:0.68rem;">${data.current_moisture_level}</span>
                                </div>
                                <div class="soil-strata-meter">
                                    <div class="sensor-probe-needle" title="Telemetry Moisture Sensor Rod"></div>
                                    <div class="soil-moisture-fill" style="height:${Math.min(100, Math.max(12, data.soil_moisture))}%; background:${soilColor}; opacity:0.88;"></div>
                                    <div class="position-absolute inset-0 w-100 h-100 d-flex flex-column justify-content-center align-items-center pointer-events-none" style="z-index:3;">
                                        <span class="fw-bold fs-5 text-dark" style="text-shadow:0 1px 3px rgba(255,255,255,0.9);">${data.soil_moisture}%</span>
                                        <small class="text-dark fw-bold" style="font-size:0.65rem; background:rgba(255,255,255,0.7); padding:1px 4px; border-radius:4px;">Moisture</small>
                                    </div>
                                </div>
                                <div class="text-center">
                                    <small class="text-muted" style="font-size:0.68rem;"><i class="fas fa-microchip text-primary me-1"></i>Digital IoT Soil Sensor</small>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Decision Explanation Banner -->
                <div class="p-3 bg-light border rounded-3 mb-4">
                    <h6 class="fw-bold text-dark mb-1">
                        <i class="fas fa-brain text-success me-2"></i>Why Did Value Iteration Choose This Action?
                    </h6>
                    <p class="text-secondary small mb-0 lh-base">
                        ${data.decision_explanation}
                    </p>
                </div>

                <!-- VALUE ITERATION CONVERGENCE DYNAMIC PROGRAMMING PLAYER -->
                <div class="vi-player-card mb-4">
                    <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-3">
                        <div class="d-flex align-items-center gap-2">
                            <span class="badge bg-success fs-6 py-2 px-3"><i class="fas fa-play-circle me-1"></i>Value Iteration Animated Player</span>
                            <span class="text-white-50 small">Observe Bellman Dynamic Programming converge iteration-by-iteration: V<sub>k+1</sub>(s)</span>
                        </div>
                        <div class="d-flex align-items-center gap-2">
                            <span class="small text-white-50">Iteration:</span>
                            <span id="p10_iter_badge" class="badge bg-warning text-dark fs-6 font-monospace">${totalIters} / ${totalIters}</span>
                            <span class="small text-white-50 ms-2">Convergence &Delta;:</span>
                            <span id="p10_delta_badge" class="badge bg-light text-dark font-monospace">${history.length > 0 ? history[history.length - 1].delta : '< 0.0001'}</span>
                        </div>
                    </div>

                    <!-- Scrubber Slider -->
                    <div class="mb-3">
                        <input type="range" class="form-range vi-scrubber-slider" id="p10_iter_slider" min="1" max="${totalIters}" value="${totalIters}">
                        <div class="d-flex justify-content-between text-white-50" style="font-size:0.72rem;">
                            <span>k = 1 (V<sub>0</sub>=0)</span>
                            <span id="p10_progress_status" class="text-success fw-bold"><i class="fas fa-check-circle me-1"></i>Converged to Optimal Policy &pi;*(s)</span>
                            <span>k = ${totalIters} (Converged)</span>
                        </div>
                    </div>

                    <!-- Playback Controls -->
                    <div class="d-flex flex-wrap align-items-center justify-content-between gap-2">
                        <div class="d-flex align-items-center gap-2">
                            <button type="button" class="btn btn-sm btn-outline-light" id="p10_btn_start" title="Go to Iteration 1">
                                <i class="fas fa-step-backward"></i> Start
                            </button>
                            <button type="button" class="btn btn-sm btn-outline-light" id="p10_btn_prev" title="Step Back">
                                <i class="fas fa-chevron-left"></i> Step
                            </button>
                            <button type="button" class="btn btn-sm btn-success px-3 fw-bold" id="p10_btn_play">
                                <i class="fas fa-play me-1" id="p10_play_icon"></i> <span id="p10_play_text">Play Convergence</span>
                            </button>
                            <button type="button" class="btn btn-sm btn-outline-light" id="p10_btn_next" title="Step Forward">
                                Step <i class="fas fa-chevron-right"></i>
                            </button>
                            <button type="button" class="btn btn-sm btn-outline-light" id="p10_btn_end" title="Jump to Final Iteration">
                                Final <i class="fas fa-step-forward"></i>
                            </button>
                        </div>
                        <div class="d-flex align-items-center gap-1">
                            <span class="small text-white-50 me-1">Speed:</span>
                            <button type="button" class="btn btn-sm btn-outline-light p10-speed-btn" data-speed="800">1x</button>
                            <button type="button" class="btn btn-sm btn-outline-light p10-speed-btn active" data-speed="400">2x</button>
                            <button type="button" class="btn btn-sm btn-outline-light p10-speed-btn" data-speed="150">5x</button>
                        </div>
                    </div>
                </div>

                <div class="row g-4 mb-4">
                    <!-- Farming State Grid with Policy Decisions -->
                    <div class="col-lg-7">
                        <div class="card h-100 border p-3">
                            <div class="d-flex align-items-center justify-content-between mb-2">
                                <h6 class="fw-bold mb-0"><i class="fas fa-th me-2 text-primary"></i>Farming MDP State Grid & Policy &pi;(s)</h6>
                                <span class="badge bg-light text-dark border">5 Moisture Levels &times; 2 Rain Forecasts</span>
                            </div>
                            <small class="text-muted d-block mb-3">
                                Green glowing cell marks your <b>Current Field Condition</b>. Observe cell values and policies update dynamically during player playback.
                            </small>
                            <div class="table-responsive farming-state-grid">
                                <table class="table table-bordered text-center mb-0 align-middle">
                                    <thead>
                                        <tr class="table-light">
                                            <th style="width:28%;">Soil Moisture</th>
                                            <th style="width:36%;"><i class="fas fa-sun text-warning me-1"></i>No Rain Expected</th>
                                            <th style="width:36%;"><i class="fas fa-cloud-rain text-info me-1"></i>Rain Expected</th>
                                        </tr>
                                    </thead>
                                    <tbody>`;

            for (let m = 0; m < moistureLabels.length; m++) {
                html += `<tr><td class="fw-bold small text-start bg-light">${moistureLabels[m]}</td>`;
                for (let r = 0; r < rainLabels.length; r++) {
                    const isCurrent = (m === currentCoord[0] && r === currentCoord[1]);
                    const pol = policyGrid[m] ? policyGrid[m][r] : "-";
                    const val = valueGrid[m] ? valueGrid[m][r] : 0.0;
                    let chipClass = "chip-none";
                    if (pol.includes("Low")) chipClass = "chip-low";
                    else if (pol.includes("Med")) chipClass = "chip-med";
                    else if (pol.includes("High")) chipClass = "chip-high";

                    html += `
                        <td class="farming-grid-cell ${isCurrent ? 'active-farmer-state' : ''}" id="p10_cell_${m}_${r}">
                            ${isCurrent ? '<div class="badge bg-success py-0 px-2 mb-1" style="font-size:0.65rem;">YOUR FIELD</div><br>' : ''}
                            <span class="fw-bold" style="font-size:0.85rem;" id="p10_cell_${m}_${r}_val">V = ${val.toFixed(2)}</span><br>
                            <span class="action-chip ${chipClass}" id="p10_cell_${m}_${r}_pol">${pol}</span>
                        </td>`;
                }
                html += `</tr>`;
            }

            html += `
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>

                    <!-- Action Q-Value Breakdown for Current State -->
                    <div class="col-lg-5">
                        <div class="card h-100 border p-3">
                            <h6 class="fw-bold mb-1"><i class="fas fa-balance-scale me-2 text-warning"></i>Action Comparison Q(s, a)</h6>
                            <small class="text-muted d-block mb-3">
                                Bellman evaluation for current state <code>[${data.current_moisture_level}, ${data.current_rain_condition}]</code>:
                            </small>
                            <div class="d-flex flex-column gap-2">`;

            qList.forEach(act => {
                const isWinner = act.action === recom;
                html += `
                    <div class="q-compare-row ${isWinner ? 'winner' : ''}">
                        <div>
                            <div class="small fw-bold">${isWinner ? '<i class="fas fa-trophy text-warning me-1"></i>' : ''}${act.action}</div>
                            <small class="text-muted">Immediate R = ${act.reward.toFixed(2)}</small>
                        </div>
                        <div class="text-end">
                            <span class="badge ${isWinner ? 'bg-success' : 'bg-secondary'} fs-6">Q = ${act.q_val.toFixed(2)}</span>
                            ${isWinner ? '<div class="text-success small fw-bold" style="font-size:0.7rem;">SELECTED &pi;*</div>' : ''}
                        </div>
                    </div>`;
            });

            html += `
                            </div>
                            <div class="mt-3 p-2 bg-light rounded text-muted" style="font-size:0.76rem;">
                                <b>Bellman Optimality:</b> The AI chooses the action maximizing expected future returns: 
                                <code>V(s) = max_a [ R(s,a) + &gamma; &Sigma; P(s'|s,a) V(s') ]</code>.
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Convergence Telemetry Bar -->
                <div class="p-2 px-3 bg-light border rounded-3 d-flex flex-wrap align-items-center justify-content-between text-muted small">
                    <div>
                        <i class="fas fa-check-circle text-success me-1"></i><b>Algorithm:</b> Value Iteration (Dynamic Programming)
                    </div>
                    <div>
                        <b>Iterations:</b> ${data.converged_iteration} | <b>Discount &gamma;:</b> ${data.gamma} | <b>Convergence &Delta;:</b> &lt; 0.0001
                    </div>
                    <div>
                        <b>Compute Time:</b> ${data.execution_time_ms} ms
                    </div>
                </div>
            </div>`;

            UIHelpers.setOutput(container, html);

            // Wire up interactive Value Iteration convergence player
            let currentIter = totalIters;
            let isPlaying = false;
            let playInterval = null;
            let playbackSpeed = 400;

            const slider = document.getElementById("p10_iter_slider");
            const iterBadge = document.getElementById("p10_iter_badge");
            const deltaBadge = document.getElementById("p10_delta_badge");
            const statusLabel = document.getElementById("p10_progress_status");
            const btnPlay = document.getElementById("p10_btn_play");
            const playIcon = document.getElementById("p10_play_icon");
            const playText = document.getElementById("p10_play_text");
            const btnPrev = document.getElementById("p10_btn_prev");
            const btnNext = document.getElementById("p10_btn_next");
            const btnStart = document.getElementById("p10_btn_start");
            const btnEnd = document.getElementById("p10_btn_end");
            const speedBtns = document.querySelectorAll(".p10-speed-btn");

            function showIteration(iterNum) {
                if (!history || history.length === 0) return;
                const idx = Math.max(1, Math.min(history.length, iterNum)) - 1;
                const record = history[idx];
                if (!record) return;

                currentIter = idx + 1;
                if (slider) slider.value = currentIter;
                if (iterBadge) iterBadge.textContent = `${currentIter} / ${totalIters}`;
                if (deltaBadge) deltaBadge.textContent = record.delta !== undefined ? record.delta.toFixed(5) : "-";
                
                if (statusLabel) {
                    if (currentIter === totalIters) {
                        statusLabel.innerHTML = '<i class="fas fa-check-circle me-1"></i>Converged to Bellman Optimality (&Delta; < 0.0001)';
                        statusLabel.className = 'text-success fw-bold';
                    } else {
                        statusLabel.innerHTML = `<i class="fas fa-sync-alt fa-spin me-1"></i>Iterating Dynamic Programming (&Delta; = ${record.delta.toFixed(4)})`;
                        statusLabel.className = 'text-warning fw-bold';
                    }
                }

                const values = record.values || [];
                const policy = record.policy || [];

                for (let m = 0; m < moistureLabels.length; m++) {
                    for (let r = 0; r < rainLabels.length; r++) {
                        const valEl = document.getElementById(`p10_cell_${m}_${r}_val`);
                        const polEl = document.getElementById(`p10_cell_${m}_${r}_pol`);
                        const cellEl = document.getElementById(`p10_cell_${m}_${r}`);
                        if (valEl && values[m] && values[m][r] !== undefined) {
                            valEl.textContent = `V = ${values[m][r].toFixed(2)}`;
                        }
                        if (polEl && policy[m] && policy[m][r] !== undefined) {
                            const pName = policy[m][r];
                            polEl.textContent = pName;
                            polEl.className = "action-chip " + (
                                pName.includes("Low") ? "chip-low" :
                                pName.includes("Med") ? "chip-med" :
                                pName.includes("High") ? "chip-high" : "chip-none"
                            );
                        }
                        if (cellEl) {
                            cellEl.classList.remove("val-update-flash");
                            void cellEl.offsetWidth;
                            cellEl.classList.add("val-update-flash");
                        }
                    }
                }
            }

            function stopPlay() {
                isPlaying = false;
                if (playInterval) {
                    clearInterval(playInterval);
                    playInterval = null;
                }
                if (playIcon) playIcon.className = "fas fa-play me-1";
                if (playText) playText.textContent = "Play Convergence";
                if (btnPlay) {
                    btnPlay.classList.remove("btn-warning");
                    btnPlay.classList.add("btn-success");
                }
            }

            function startPlay() {
                if (currentIter >= totalIters) {
                    currentIter = 1;
                    showIteration(1);
                }
                isPlaying = true;
                if (playIcon) playIcon.className = "fas fa-pause me-1";
                if (playText) playText.textContent = "Pause";
                if (btnPlay) {
                    btnPlay.classList.remove("btn-success");
                    btnPlay.classList.add("btn-warning");
                }
                playInterval = setInterval(() => {
                    if (currentIter < totalIters) {
                        showIteration(currentIter + 1);
                    } else {
                        stopPlay();
                    }
                }, playbackSpeed);
            }

            if (btnPlay) {
                btnPlay.addEventListener("click", () => {
                    if (isPlaying) stopPlay();
                    else startPlay();
                });
            }

            if (btnPrev) {
                btnPrev.addEventListener("click", () => {
                    stopPlay();
                    if (currentIter > 1) showIteration(currentIter - 1);
                });
            }

            if (btnNext) {
                btnNext.addEventListener("click", () => {
                    stopPlay();
                    if (currentIter < totalIters) showIteration(currentIter + 1);
                });
            }

            if (btnStart) {
                btnStart.addEventListener("click", () => {
                    stopPlay();
                    showIteration(1);
                });
            }

            if (btnEnd) {
                btnEnd.addEventListener("click", () => {
                    stopPlay();
                    showIteration(totalIters);
                });
            }

            if (slider) {
                slider.addEventListener("input", (e) => {
                    stopPlay();
                    showIteration(parseInt(e.target.value, 10));
                });
            }

            speedBtns.forEach(b => {
                b.addEventListener("click", () => {
                    speedBtns.forEach(btn => btn.classList.remove("active"));
                    b.classList.add("active");
                    playbackSpeed = parseInt(b.dataset.speed, 10) || 400;
                    if (isPlaying) {
                        stopPlay();
                        startPlay();
                    }
                });
            });
        }
    },

    // ==========================================================================
    // PRACTICAL 11: AI-BASED CROP DISEASE ADVISORY & LOGIC REASONING
    // ==========================================================================
    initPractical_11() {
        const queryEl = document.getElementById("p11_query");
        const fieldEl = document.getElementById("p11_field_name");
        const cropEl = document.getElementById("p11_crop_type");

        window.runP11 = async () => {
            const checkedBoxes = document.querySelectorAll(".p11_fact_chk:checked");
            const facts = Array.from(checkedBoxes).map(cb => cb.value);
            const query = queryEl ? queryEl.value : "FUNGAL_RISK";
            const field_name = fieldEl && fieldEl.value.trim() ? fieldEl.value.trim() : "Gujarat_Cotton_FieldA";
            const crop_type = cropEl ? cropEl.value : "Cotton";

            const res = await fetch("/api/practical/11/run", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ facts, query, field_name, crop_type })
            });
            const data = await res.json();
            renderP11Output(data);
        };

        window.loadP11Scenario = (num) => {
            document.querySelectorAll(".p11_fact_chk").forEach(cb => cb.checked = false);

            if (num === 1) {
                // Leaf Spots + High Humidity -> Fungal Blight Risk
                if (fieldEl) fieldEl.value = "Gujarat_Field_A";
                if (cropEl) cropEl.value = "Cotton";
                if (queryEl) queryEl.value = "FUNGAL_RISK";
                ["LEAF_SPOTS", "HIGH_HUMIDITY"].forEach(id => {
                    const el = document.querySelector(`.p11_fact_chk[value="${id}"]`);
                    if (el) el.checked = true;
                });
            } else if (num === 2) {
                // Insects + Curling + Yellowing -> Cotton Leaf Curl Virus
                if (fieldEl) fieldEl.value = "Gujarat_Field_B";
                if (cropEl) cropEl.value = "Cotton";
                if (queryEl) queryEl.value = "VIRAL_VECTOR_RISK";
                ["INSECTS_VISIBLE", "LEAF_CURLING", "LEAF_YELLOWING"].forEach(id => {
                    const el = document.querySelector(`.p11_fact_chk[value="${id}"]`);
                    if (el) el.checked = true;
                });
            } else if (num === 3) {
                // Waterlogged + Yellowing -> Root Rot Danger
                if (fieldEl) fieldEl.value = "Saurashtra_Field_C";
                if (cropEl) cropEl.value = "Groundnut";
                if (queryEl) queryEl.value = "ROOT_ROT_RISK";
                ["LEAF_YELLOWING", "WATERLOGGED"].forEach(id => {
                    const el = document.querySelector(`.p11_fact_chk[value="${id}"]`);
                    if (el) el.checked = true;
                });
            } else if (num === 4) {
                // Powdery Mildew Infection
                if (fieldEl) fieldEl.value = "North_Plot_Wheat";
                if (cropEl) cropEl.value = "Wheat";
                if (queryEl) queryEl.value = "POWDERY_MILDEW_ALERT";
                ["POWDERY_RESIDUE", "HIGH_HUMIDITY"].forEach(id => {
                    const el = document.querySelector(`.p11_fact_chk[value="${id}"]`);
                    if (el) el.checked = true;
                });
            } else if (num === 5) {
                // Healthy field
                if (fieldEl) fieldEl.value = "Model_Farm_Field";
                if (cropEl) cropEl.value = "Cotton";
                if (queryEl) queryEl.value = "INSPECT_LEAVES";
            }
            window.runP11();
        };

        window.loadExampleP11 = () => {
            window.loadP11Scenario(1);
        };

        window.resetP11 = () => {
            document.querySelectorAll(".p11_fact_chk").forEach(cb => cb.checked = false);
            if (fieldEl) fieldEl.value = "Gujarat_Cotton_FieldA";
            if (cropEl) cropEl.value = "Cotton";
            if (queryEl) queryEl.value = "FUNGAL_RISK";
            const container = document.getElementById("p11_output_container");
            if (container) {
                container.innerHTML = `
                    <div class="output-empty">
                        <i class="fas fa-seedling fa-2x mb-2 d-block" style="color:var(--teal)"></i>
                        Assert observed field symptoms above and click <b>Analyze Field & Reason Rules</b>.
                    </div>`;
            }
        };

        function renderP11Output(data) {
            const container = document.getElementById("p11_output_container");
            if (!container) return;

            const fc = data.forward_chaining || {};
            const res = data.resolution || {};
            const steps = fc.inference_steps || [];
            const facts = data.asserted_facts || [];
            const rules = data.knowledge_rules || [];
            const risk = data.risk_level || "HEALTHY";

            // Visual symptom flags for leaf animation
            const hasSpots = facts.includes("LEAF_SPOTS");
            const hasHumidity = facts.includes("HIGH_HUMIDITY");
            const hasYellowing = facts.includes("LEAF_YELLOWING");
            const hasWaterlogged = facts.includes("WATERLOGGED");
            const hasInsects = facts.includes("INSECTS_VISIBLE");
            const hasCurling = facts.includes("LEAF_CURLING");
            const hasPowdery = facts.includes("POWDERY_RESIDUE");

            let riskTheme = "bg-success";
            let riskBadgeText = "HEALTHY & NORMAL";
            if (risk === "HIGH_ALERT") {
                riskTheme = "bg-danger";
                riskBadgeText = "HIGH ALERT: URGENT DISEASE / ROT RISK";
            } else if (risk === "WARNING") {
                riskTheme = "bg-warning text-dark";
                riskBadgeText = "PATHOLOGICAL WARNING: INTERVENTION ADVISED";
            } else if (risk === "MONITORING") {
                riskTheme = "bg-info text-dark";
                riskBadgeText = "MONITORING ADVISORY";
            }

            let html = UIHelpers.sceneBanner(11, [
                { icon: "fa-map-marker-alt", val: data.field_name || "Field_A", lbl: "Field (FOL Object)" },
                { icon: "fa-leaf", val: data.crop_type || "Cotton", lbl: "Crop" },
                { icon: "fa-shield-virus", val: riskBadgeText.split(":")[0], lbl: "Risk Level" },
                { icon: "fa-link", val: `${steps.length} Rules Fired`, lbl: "Modus Ponens" }
            ]);

            html += `
            <div class="anim-fade-up">
                <!-- Agricultural Advisory Hero Banner -->
                <div class="card border mb-4 p-3 shadow-sm" style="border-radius:14px; background:linear-gradient(135deg, #f0fdf4 0%, #ffffff 100%);">
                    <div class="d-flex flex-wrap align-items-center justify-content-between gap-3">
                        <div class="d-flex align-items-center gap-3">
                            <div class="p-3 rounded-circle text-center shadow-sm" style="width:60px; height:60px; display:grid; place-content:center; background:#ecfdf5; border:2px solid #10b981;">
                                <i class="fas fa-brain fa-2x text-success"></i>
                            </div>
                            <div>
                                <span class="badge ${riskTheme} px-2 py-1 mb-1 font-monospace">${riskBadgeText}</span>
                                <h4 class="fw-bold mb-0 text-dark">Advisory for ${data.field_name} (${data.crop_type})</h4>
                                <div class="text-secondary small mt-1">
                                    <i class="fas fa-bullseye me-1 text-primary"></i>Target Query <b>${data.query}</b>: 
                                    <span class="badge ${fc.is_proven ? 'bg-success' : 'bg-danger'} font-monospace ms-1">
                                        ${fc.is_proven ? 'PROVEN BY MODUS PONENS' : 'UNPROVEN (NOT DERIVED)'}
                                    </span>
                                </div>
                            </div>
                        </div>
                        <div class="text-end">
                            <span class="badge bg-light text-dark border p-2 text-start">
                                <div class="fw-bold small text-muted">Inference Engine:</div>
                                <div class="text-success fw-bold">FOL Forward Chaining + SymPy Resolution</div>
                            </span>
                        </div>
                    </div>
                    <div class="mt-3 p-3 bg-light rounded-3 border">
                        <h6 class="fw-bold text-dark mb-1"><i class="fas fa-stethoscope text-success me-2"></i>Synthesized Crop Advisory:</h6>
                        <p class="mb-0 text-secondary small lh-base">${data.advisory_summary}</p>
                    </div>
                </div>

                <!-- ANIMATED BOTANICAL CROP LEAF INSPECTION STAGE -->
                <div class="crop-leaf-stage mb-4">
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <div>
                            <span class="badge bg-success-subtle text-success border border-success fw-bold">
                                <i class="fas fa-microscope me-1"></i>VIRTUAL SPECIMEN LEAF INSPECTION
                            </span>
                            <h6 class="fw-bold mb-0 mt-1">${data.crop_type} Foliar Observation Canvas (${data.field_name})</h6>
                        </div>
                        <div class="small text-muted">
                            Active Symptoms: <b>${facts.length} asserted</b>
                        </div>
                    </div>

                    <div class="leaf-inspection-canvas">
                        <!-- High Humidity Mist Overlay -->
                        ${hasHumidity ? `
                            <div class="humidity-mist-cloud">
                                <span class="mist-particle-drop" style="left:20%; top:25%; animation-delay:0.1s;"></span>
                                <span class="mist-particle-drop" style="left:35%; top:60%; animation-delay:0.4s;"></span>
                                <span class="mist-particle-drop" style="left:55%; top:30%; animation-delay:0.2s;"></span>
                                <span class="mist-particle-drop" style="left:70%; top:65%; animation-delay:0.5s;"></span>
                                <span class="mist-particle-drop" style="left:80%; top:20%; animation-delay:0.3s;"></span>
                            </div>
                        ` : ''}

                        <!-- Botanical Plant Leaf Specimen -->
                        <div class="leaf-specimen-shape ${hasYellowing ? 'leaf-yellowing' : ''} ${hasCurling ? 'leaf-curled' : ''}">
                            <div class="leaf-vein-main"></div>

                            <!-- Necrotic Fungal Spots -->
                            ${hasSpots ? `
                                <div class="leaf-spot-item" style="top:30px; left:40px; animation-delay:0.1s;" title="Necrotic Lesion (P)"></div>
                                <div class="leaf-spot-item" style="top:75px; left:80px; width:22px; height:22px; animation-delay:0.3s;" title="Cercospora Blight Spot (P)"></div>
                                <div class="leaf-spot-item" style="top:120px; left:50px; animation-delay:0.5s;" title="Foliar Spot (P)"></div>
                                <div class="leaf-spot-item" style="top:150px; left:95px; width:18px; height:18px; animation-delay:0.2s;" title="Spotted Tissue (P)"></div>
                            ` : ''}

                            <!-- White Powdery Mildew Overlay -->
                            ${hasPowdery ? `
                                <div class="powdery-mildew-overlay" title="Powdery Mildew White Fungal Spores (M)"></div>
                            ` : ''}

                            <!-- Crawling Insect Pests -->
                            ${hasInsects ? `
                                <span class="pest-sprite" style="top:45px; left:60px; animation-delay:0s;" title="Aphid/Whitefly (I)">🪰</span>
                                <span class="pest-sprite" style="top:110px; left:75px; animation-delay:1.2s;" title="Sucking Pest (I)">🦗</span>
                                <span class="pest-sprite" style="top:140px; left:35px; animation-delay:0.6s;" title="Aphid Colony (I)">🐜</span>
                            ` : ''}
                        </div>
                    </div>

                    <!-- Visual Symptoms Legend Bar -->
                    <div class="d-flex flex-wrap justify-content-center gap-2 mt-2 pt-2 border-top text-muted small" style="font-size:0.75rem;">
                        <span class="badge ${hasSpots ? 'bg-danger' : 'bg-light text-muted border'}">
                            <i class="fas fa-circle me-1"></i>Leaf Spots: ${hasSpots ? 'ACTIVE' : 'None'}
                        </span>
                        <span class="badge ${hasHumidity ? 'bg-info text-dark' : 'bg-light text-muted border'}">
                            <i class="fas fa-tint me-1"></i>High Humidity: ${hasHumidity ? '>=80%' : 'Normal'}
                        </span>
                        <span class="badge ${hasYellowing ? 'bg-warning text-dark' : 'bg-light text-muted border'}">
                            <i class="fas fa-sun me-1"></i>Chlorosis Yellowing: ${hasYellowing ? 'PRESENT' : 'None'}
                        </span>
                        <span class="badge ${hasWaterlogged ? 'bg-primary' : 'bg-light text-muted border'}">
                            <i class="fas fa-water me-1"></i>Waterlogged Soil: ${hasWaterlogged ? 'SATURATED' : 'Drained'}
                        </span>
                        <span class="badge ${hasInsects ? 'bg-danger' : 'bg-light text-muted border'}">
                            <i class="fas fa-bug me-1"></i>Pests: ${hasInsects ? 'SPOTTED' : 'None'}
                        </span>
                        <span class="badge ${hasCurling ? 'bg-secondary' : 'bg-light text-muted border'}">
                            <i class="fas fa-compress-arrows-alt me-1"></i>Curling: ${hasCurling ? 'CURLING' : 'Flat'}
                        </span>
                        <span class="badge ${hasPowdery ? 'bg-info text-dark' : 'bg-light text-muted border'}">
                            <i class="fas fa-snowflake me-1"></i>Powdery Spores: ${hasPowdery ? 'DETECTED' : 'None'}
                        </span>
                    </div>
                </div>

                <!-- REASONING INFERENCE RESULTS: METHOD 1 & METHOD 2 -->
                <div class="row g-4 mb-4">
                    <!-- Method 1: Forward Chaining Trace Flowchart -->
                    <div class="col-lg-7">
                        <div class="card h-100 border p-3">
                            <div class="d-flex align-items-center justify-content-between mb-2">
                                <h6 class="fw-bold mb-0">
                                    <i class="fas fa-project-diagram me-2 text-success"></i>Method 1: Forward Chaining (Modus Ponens Trace)
                                </h6>
                                <span class="badge bg-success-subtle text-success border border-success">
                                    ${steps.length} Deduction Step${steps.length === 1 ? '' : 's'}
                                </span>
                            </div>
                            <small class="text-muted d-block mb-3">
                                Starts with asserted symptoms and applies Modus Ponens Horn clauses to derive new farming facts:
                            </small>

                            <div class="trace-flow-p11">`;

            if (steps.length === 0) {
                html += `
                    <div class="p-4 text-center bg-light border rounded-3 text-muted">
                        <i class="fas fa-info-circle fa-2x mb-2 d-block text-secondary"></i>
                        No inference rules fired. Current field observations do not trigger any pathological Horn clauses.
                    </div>`;
            } else {
                steps.forEach(st => {
                    const isAlert = st.derived_key.includes("RISK") || st.derived_key.includes("ALERT");
                    const cardClass = isAlert ? "derives-alert" : "";

                    html += `
                        <div class="deduction-card ${cardClass}">
                            <div class="d-flex justify-content-between align-items-center mb-1">
                                <div class="d-flex align-items-center gap-2">
                                    <span class="badge bg-dark font-monospace">Step ${st.step}</span>
                                    <span class="fw-bold text-dark small">${st.rule_id}: ${st.rule_title}</span>
                                </div>
                                <span class="modus-ponens-badge">Modus Ponens</span>
                            </div>

                            <div class="small text-secondary mb-1">
                                <b>Antecedents Satisfied:</b> <span class="text-dark">${st.antecedents_satisfied.join(" AND ")}</span>
                            </div>

                            <div class="p-2 bg-light border rounded small d-flex align-items-center justify-content-between">
                                <div>
                                    <span class="text-muted" style="font-size:0.75rem;">DERIVED CONCLUSION:</span><br>
                                    <b class="text-success"><i class="fas fa-check-circle me-1"></i>${st.derived_fact}</b>
                                </div>
                                <span class="badge bg-dark-subtle text-dark border">${st.category}</span>
                            </div>

                            <div class="ground-fol-code">
                                <span>FOL Ground Substitution (x &rarr; ${data.field_name}):</span><br>
                                <code>${st.ground_instance}</code>
                            </div>

                            <small class="text-muted d-block mt-1" style="font-size:0.75rem;">
                                <i>Reasoning:</i> ${st.explanation}
                            </small>
                        </div>`;
                });
            }

            html += `
                            </div>
                        </div>
                    </div>

                    <!-- Method 2: SymPy Resolution Proof & Applied Rules -->
                    <div class="col-lg-5">
                        <div class="card h-100 border p-3">
                            <h6 class="fw-bold mb-2">
                                <i class="fas fa-check-double me-2 text-primary"></i>Method 2: SymPy Resolution Refutation Proof
                            </h6>
                            <small class="text-muted d-block mb-3">
                                Tests whether <code>KB &and; &not;Query</code> is unsatisfiable (Contradiction &perp; derived):
                            </small>

                            <div class="p-3 bg-light border rounded-3 mb-3">
                                <div class="d-flex justify-content-between align-items-center mb-2">
                                    <span class="small fw-bold">Theorem Proof:</span>
                                    <span class="badge ${res.is_proven ? 'bg-success' : 'bg-danger'} fs-6">
                                        ${res.is_proven ? 'THEOREM PROVED' : 'NOT PROVED'}
                                    </span>
                                </div>
                                <p class="small text-secondary mb-2" style="font-size:0.8rem;">
                                    <b>Resolution Status:</b> ${res.refutation_status}
                                </p>
                                <div class="p-2 bg-dark rounded text-light font-monospace small" style="font-size:0.72rem; word-break:break-all; max-height:100px; overflow-y:auto;">
                                    <span class="text-success-emphasis">CNF Formula (KB &and; &not;${data.query}):</span><br>
                                    ${res.cnf_formula || '-'}
                                </div>
                            </div>

                            <!-- Knowledge Base Rules Matched Breakdown -->
                            <h6 class="fw-bold mb-2"><i class="fas fa-book me-2 text-secondary"></i>Knowledge Base Rules Matched</h6>
                            <div class="d-flex flex-column gap-2" style="max-height:220px; overflow-y:auto;">`;

            rules.forEach(r => {
                const fired = steps.some(s => s.rule_id === r.id);
                html += `
                    <div class="p-2 border rounded small ${fired ? 'bg-success-subtle border-success' : 'bg-light text-muted'}">
                        <div class="d-flex justify-content-between align-items-center">
                            <b>${r.id}: ${r.title}</b>
                            <span class="badge ${fired ? 'bg-success' : 'bg-secondary'}" style="font-size:0.65rem;">
                                ${fired ? 'FIRED' : 'INACTIVE'}
                            </span>
                        </div>
                        <code class="d-block mt-1" style="font-size:0.72rem;">${r.prop_formula}</code>
                    </div>`;
            });

            html += `
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Execution Telemetry Bar -->
                <div class="p-2 px-3 bg-light border rounded-3 d-flex flex-wrap align-items-center justify-content-between text-muted small">
                    <div>
                        <i class="fas fa-check-circle text-success me-1"></i><b>Logic Reasoning Engine:</b> Horn Clause Forward Chaining + SymPy Resolution Proof
                    </div>
                    <div>
                        <b>Forward Chaining:</b> ${fc.execution_time_ms} ms | <b>SymPy Resolution:</b> ${res.execution_time_ms} ms
                    </div>
                </div>
            </div>`;

            UIHelpers.setOutput(container, html);
        }
    },

    // ==========================================================================
    // PRACTICAL 12: SUPERVISED AI LEARNING MODEL COMPARISON
    // ==========================================================================
    initPractical_12() {
        let currentDataset = "student";
        let customCsvText = null;
        let lastBenchmarkData = null;

        const STUDENT_FEATURES = [
            { id: "studytime", name: "Weekly Study Time (studytime)", def: true },
            { id: "failures", name: "Past Failures (failures)", def: true },
            { id: "absences", name: "School Absences (absences)", def: true },
            { id: "Medu", name: "Mother Education (Medu)", def: true },
            { id: "Fedu", name: "Father Education (Fedu)", def: true },
            { id: "freetime", name: "Free Time (freetime)", def: true },
            { id: "goout", name: "Going Out (goout)", def: true },
            { id: "health", name: "Health Status (health)", def: true },
            { id: "age", name: "Student Age (age)", def: true }
        ];

        const IRIS_FEATURES = [
            { id: "sepal_length", name: "Sepal Length (cm)", def: true },
            { id: "sepal_width", name: "Sepal Width (cm)", def: true },
            { id: "petal_length", name: "Petal Length (cm)", def: true },
            { id: "petal_width", name: "Petal Width (cm)", def: true }
        ];

        function renderFeatureCheckboxes(features) {
            const container = document.getElementById("p12_features_container");
            if (!container) return;
            container.innerHTML = features.map(f => `
                <div class="form-check form-check-inline bg-white px-2 py-1 border rounded" style="font-size:0.78rem;">
                    <input class="form-check-input p12_feat_chk" type="checkbox" value="${f.id}" id="feat_${f.id}" ${f.def ? 'checked' : ''}>
                    <label class="form-check-label fw-semibold" for="feat_${f.id}">${f.name}</label>
                </div>
            `).join("");
        }

        function updatePredictionRow(dataset) {
            const row = document.getElementById("p12_student_inputs_row");
            if (!row) return;

            if (dataset === "iris") {
                row.innerHTML = `
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Sepal Length:</label>
                        <input type="number" id="p12_in_sepal_length" class="form-control form-control-sm" value="5.8" step="0.1">
                    </div>
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Sepal Width:</label>
                        <input type="number" id="p12_in_sepal_width" class="form-control form-control-sm" value="3.0" step="0.1">
                    </div>
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Petal Length:</label>
                        <input type="number" id="p12_in_petal_length" class="form-control form-control-sm" value="4.3" step="0.1">
                    </div>
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Petal Width:</label>
                        <input type="number" id="p12_in_petal_width" class="form-control form-control-sm" value="1.3" step="0.1">
                    </div>
                    <div class="col-md-4 col-12 d-flex align-items-end">
                        <button type="button" class="btn btn-sm btn-success w-100 fw-bold" onclick="window.runP12SinglePredict()">
                            <i class="fas fa-magic me-1"></i> Predict Flower Species
                        </button>
                    </div>
                `;
            } else {
                row.innerHTML = `
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Study Time:</label>
                        <select id="p12_in_studytime" class="form-select form-select-sm">
                            <option value="1">1: &lt; 2 hrs/wk</option>
                            <option value="2" selected>2: 2 - 5 hrs/wk</option>
                            <option value="3">3: 5 - 10 hrs/wk</option>
                            <option value="4">4: &gt; 10 hrs/wk</option>
                        </select>
                    </div>
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Past Failures:</label>
                        <select id="p12_in_failures" class="form-select form-select-sm">
                            <option value="0" selected>0 failures</option>
                            <option value="1">1 failure</option>
                            <option value="2">2 failures</option>
                            <option value="3">3 failures</option>
                        </select>
                    </div>
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Absences:</label>
                        <input type="number" id="p12_in_absences" class="form-control form-control-sm" value="4" min="0" max="75">
                    </div>
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Mother Ed (Medu):</label>
                        <select id="p12_in_medu" class="form-select form-select-sm">
                            <option value="0">0: None</option>
                            <option value="1">1: Primary</option>
                            <option value="2">2: 5th-9th</option>
                            <option value="3" selected>3: Secondary</option>
                            <option value="4">4: Higher Ed</option>
                        </select>
                    </div>
                    <div class="col-md-2 col-6">
                        <label class="form-label small fw-bold mb-0">Father Ed (Fedu):</label>
                        <select id="p12_in_fedu" class="form-select form-select-sm">
                            <option value="0">0: None</option>
                            <option value="1">1: Primary</option>
                            <option value="2">2: 5th-9th</option>
                            <option value="3" selected>3: Secondary</option>
                            <option value="4">4: Higher Ed</option>
                        </select>
                    </div>
                    <div class="col-md-2 col-12 d-flex align-items-end">
                        <button type="button" class="btn btn-sm btn-success w-100 fw-bold" onclick="window.runP12SinglePredict()">
                            <i class="fas fa-magic me-1"></i> Predict Outcome
                        </button>
                    </div>
                `;
            }
        }

        async function fetchAndSetupDataset(datasetName) {
            currentDataset = datasetName;
            try {
                const res = await fetch(`/api/practical/12/dataset-info?dataset=${datasetName}`);
                const data = await res.json();

                // Safe Update HUD
                const hudRows = document.getElementById("p12_hud_rows");
                if (hudRows && data.total_rows !== undefined) {
                    hudRows.innerHTML = `<i class="fas fa-table me-1 text-primary"></i>Records: <b>${data.total_rows}</b>`;
                }
                const hudTarget = document.getElementById("p12_hud_target");
                if (hudTarget && data.default_target) {
                    hudTarget.innerHTML = `<i class="fas fa-bullseye me-1 text-danger"></i>Target: <b>${data.default_target}</b>`;
                }
                const hudDist = document.getElementById("p12_hud_dist");
                if (hudDist) {
                    const distStr = Object.entries(data.class_distribution || {}).map(([k, v]) => `${k}: ${v}`).join(" | ");
                    hudDist.innerText = distStr || "Balanced";
                }

                // Safe update target dropdown
                const targetSelect = document.getElementById("p12_target_col");
                if (targetSelect && data.default_target) {
                    targetSelect.innerHTML = `<option value="${data.default_target}" selected>${data.default_target}</option>`;
                }

                // Update features
                if (datasetName === "iris") {
                    renderFeatureCheckboxes(IRIS_FEATURES);
                } else {
                    renderFeatureCheckboxes(STUDENT_FEATURES);
                }

                updatePredictionRow(datasetName);
                bindP12InputListeners();
                await window.runP12Benchmark();
            } catch (err) {
                console.error("fetchAndSetupDataset failed:", err);
            }
        }

        window.onP12DatasetChange = async () => {
            const selEl = document.getElementById("p12_dataset_select");
            const sel = selEl ? selEl.value : "student";
            const uploadBox = document.getElementById("p12_upload_box");
            if (sel === "custom") {
                if (uploadBox) uploadBox.classList.remove("d-none");
            } else {
                if (uploadBox) uploadBox.classList.add("d-none");
                await fetchAndSetupDataset(sel);
            }
        };

        window.uploadCustomP12CSV = async () => {
            const fileInput = document.getElementById("p12_csv_file");
            if (!fileInput || !fileInput.files || fileInput.files.length === 0) {
                alert("Please select a CSV file first.");
                return;
            }
            const file = fileInput.files[0];
            const formData = new FormData();
            formData.append("file", file);

            try {
                const res = await fetch("/api/practical/12/upload", {
                    method: "POST",
                    body: formData
                });
                const data = await res.json();
                if (data.error) {
                    alert("Upload error: " + data.error);
                    return;
                }
                customCsvText = data.custom_csv_text;
                currentDataset = "custom";

                // Update HUD
                const hudRows = document.getElementById("p12_hud_rows");
                if (hudRows) hudRows.innerHTML = `<i class="fas fa-table me-1 text-primary"></i>Records: <b>${data.total_rows}</b>`;
                const hudTarget = document.getElementById("p12_hud_target");
                if (hudTarget) hudTarget.innerHTML = `<i class="fas fa-bullseye me-1 text-danger"></i>Target: <b>${data.default_target}</b>`;

                const hudDist = document.getElementById("p12_hud_dist");
                if (hudDist) {
                    const distStr = Object.entries(data.class_distribution || {}).map(([k, v]) => `${k}: ${v}`).join(" | ");
                    hudDist.innerText = distStr || "Custom";
                }

                // Update target dropdown
                const targetSelect = document.getElementById("p12_target_col");
                if (targetSelect && data.columns) {
                    targetSelect.innerHTML = data.columns.map(c => `
                        <option value="${c}" ${c === data.default_target ? 'selected' : ''}>${c}</option>
                    `).join("");
                }

                // Update features checkboxes
                if (data.columns) {
                    const featureObjs = data.columns
                        .filter(c => c !== data.default_target)
                        .map(c => ({ id: c, name: c, def: true }));
                    renderFeatureCheckboxes(featureObjs);
                }

                await window.runP12Benchmark();
            } catch (err) {
                alert("Failed to parse custom CSV: " + err);
            }
        };

        window.runP12Benchmark = async () => {
            const container = document.getElementById("p12_output_container");
            if (container) {
                UIHelpers.setLoading(container, "Training machine learning algorithms and evaluating test holdout...");
            }

            const selectedFeatures = Array.from(document.querySelectorAll(".p12_feat_chk:checked")).map(el => el.value);
            const selectedAlgorithms = Array.from(document.querySelectorAll(".p12_algo_chk:checked")).map(el => el.value);
            const targetCol = document.getElementById("p12_target_col")?.value || (currentDataset === "iris" ? "species" : "pass_fail");
            const testSplit = parseFloat(document.getElementById("p12_test_split")?.value || "0.20");
            const seed = parseInt(document.getElementById("p12_seed")?.value || "42");
            const knnK = parseInt(document.getElementById("p12_knn_k")?.value || "5");
            const treeDepth = parseInt(document.getElementById("p12_tree_depth")?.value || "4");
            const percIter = parseInt(document.getElementById("p12_perc_iter")?.value || "1000");

            const payload = {
                dataset_name: currentDataset,
                custom_csv_text: customCsvText,
                selected_features: selectedFeatures.length > 0 ? selectedFeatures : undefined,
                target_col: targetCol,
                test_size: testSplit,
                random_state: seed,
                algorithms: selectedAlgorithms.length > 0 ? selectedAlgorithms : ["k-NN", "Decision Tree", "Naive Bayes", "Perceptron"],
                knn_k: knnK,
                tree_depth: treeDepth,
                perceptron_iter: percIter
            };

            try {
                const res = await fetch("/api/practical/12/train", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(payload)
                });
                const data = await res.json();
                lastBenchmarkData = data;
                renderP12Output(data);
            } catch (err) {
                if (container) {
                    UIHelpers.setOutput(container, `<div class="alert alert-danger">Benchmark failed: ${err}</div>`);
                }
            }
        };

        // Main run button alias
        window.runP12 = window.runP12Benchmark;

        window.runP12SinglePredict = async () => {
            let features = {};
            if (currentDataset === "iris") {
                features = {
                    sepal_length: parseFloat(document.getElementById("p12_in_sepal_length")?.value || 5.8),
                    sepal_width: parseFloat(document.getElementById("p12_in_sepal_width")?.value || 3.0),
                    petal_length: parseFloat(document.getElementById("p12_in_petal_length")?.value || 4.3),
                    petal_width: parseFloat(document.getElementById("p12_in_petal_width")?.value || 1.3)
                };
            } else {
                features = {
                    studytime: parseFloat(document.getElementById("p12_in_studytime")?.value || 2),
                    failures: parseFloat(document.getElementById("p12_in_failures")?.value || 0),
                    absences: parseFloat(document.getElementById("p12_in_absences")?.value || 4),
                    Medu: parseFloat(document.getElementById("p12_in_medu")?.value || 3),
                    Fedu: parseFloat(document.getElementById("p12_in_fedu")?.value || 3),
                    freetime: 3,
                    goout: 3,
                    health: 4,
                    age: 17
                };
            }

            try {
                const res = await fetch("/api/practical/12/predict", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ features })
                });
                const data = await res.json();
                renderSinglePredictionResult(data);
                renderP12Canvas(currentVizMode);
            } catch (err) {
                alert("Prediction failed: " + err);
            }
        };

        
        let currentVizMode = "knn";

        // Representative 2D points for visual simulator
        const studentSamples = [
            // Passing students (high studytime, low risk)
            { x: 3.8, y: 1.5, label: "Pass" }, { x: 3.5, y: 2.2, label: "Pass" },
            { x: 4.0, y: 0.8, label: "Pass" }, { x: 3.2, y: 3.0, label: "Pass" },
            { x: 3.6, y: 2.0, label: "Pass" }, { x: 2.8, y: 3.5, label: "Pass" },
            { x: 3.0, y: 1.8, label: "Pass" }, { x: 2.5, y: 4.2, label: "Pass" },
            { x: 3.4, y: 2.7, label: "Pass" }, { x: 2.9, y: 2.4, label: "Pass" },
            { x: 2.6, y: 3.8, label: "Pass" }, { x: 3.1, y: 1.2, label: "Pass" },
            { x: 2.7, y: 4.8, label: "Pass" }, { x: 3.3, y: 3.1, label: "Pass" },
            { x: 2.4, y: 5.0, label: "Pass" }, { x: 3.7, y: 1.0, label: "Pass" },
            { x: 2.3, y: 5.5, label: "Pass" }, { x: 2.8, y: 4.0, label: "Pass" },
            { x: 3.0, y: 2.6, label: "Pass" }, { x: 2.5, y: 3.2, label: "Pass" },
            { x: 3.9, y: 0.5, label: "Pass" }, { x: 2.2, y: 6.2, label: "Pass" },
            { x: 3.2, y: 4.5, label: "Pass" }, { x: 2.7, y: 2.9, label: "Pass" },
            // Borderline / Failing students (low studytime, high risk)
            { x: 1.2, y: 14.5, label: "Fail" }, { x: 1.0, y: 16.0, label: "Fail" },
            { x: 1.5, y: 12.8, label: "Fail" }, { x: 1.1, y: 18.2, label: "Fail" },
            { x: 1.8, y: 11.0, label: "Fail" }, { x: 1.3, y: 13.5, label: "Fail" },
            { x: 1.0, y: 15.2, label: "Fail" }, { x: 1.6, y: 10.4, label: "Fail" },
            { x: 1.4, y: 12.0, label: "Fail" }, { x: 1.2, y: 17.0, label: "Fail" },
            { x: 1.9, y: 9.5, label: "Fail" },  { x: 1.5, y: 14.0, label: "Fail" },
            { x: 2.0, y: 8.8, label: "Fail" },  { x: 1.1, y: 13.0, label: "Fail" },
            { x: 1.7, y: 10.8, label: "Fail" }, { x: 1.3, y: 15.5, label: "Fail" },
            { x: 2.1, y: 9.8, label: "Fail" },  { x: 1.0, y: 12.5, label: "Fail" },
            { x: 1.4, y: 16.5, label: "Fail" }, { x: 2.0, y: 11.5, label: "Fail" }
        ];

        const irisSamples = [
            // Setosa
            { x: 1.4, y: 0.2, label: "Setosa" }, { x: 1.3, y: 0.2, label: "Setosa" },
            { x: 1.5, y: 0.2, label: "Setosa" }, { x: 1.4, y: 0.3, label: "Setosa" },
            { x: 1.7, y: 0.4, label: "Setosa" }, { x: 1.5, y: 0.4, label: "Setosa" },
            { x: 1.6, y: 0.2, label: "Setosa" }, { x: 1.2, y: 0.2, label: "Setosa" },
            // Versicolor
            { x: 4.7, y: 1.4, label: "Versicolor" }, { x: 4.5, y: 1.5, label: "Versicolor" },
            { x: 4.9, y: 1.5, label: "Versicolor" }, { x: 4.0, y: 1.3, label: "Versicolor" },
            { x: 4.6, y: 1.3, label: "Versicolor" }, { x: 3.9, y: 1.4, label: "Versicolor" },
            { x: 4.2, y: 1.2, label: "Versicolor" }, { x: 4.4, y: 1.4, label: "Versicolor" },
            // Virginica
            { x: 6.0, y: 2.5, label: "Virginica" }, { x: 5.1, y: 1.9, label: "Virginica" },
            { x: 5.9, y: 2.1, label: "Virginica" }, { x: 5.6, y: 1.8, label: "Virginica" },
            { x: 5.8, y: 2.2, label: "Virginica" }, { x: 6.6, y: 2.1, label: "Virginica" },
            { x: 6.3, y: 2.5, label: "Virginica" }, { x: 5.5, y: 2.4, label: "Virginica" }
        ];

        function bindP12InputListeners() {
            const inputIds = [
                "p12_in_studytime", "p12_in_failures", "p12_in_absences", "p12_in_medu", "p12_in_fedu",
                "p12_in_sepal_length", "p12_in_sepal_width", "p12_in_petal_length", "p12_in_petal_width",
                "p12_knn_k", "p12_tree_depth"
            ];
            inputIds.forEach(id => {
                const el = document.getElementById(id);
                if (el) {
                    el.addEventListener("input", () => {
                        renderP12Canvas(currentVizMode);
                    });
                    el.addEventListener("change", () => {
                        renderP12Canvas(currentVizMode);
                    });
                }
            });
        }

        window.setP12VizMode = (mode) => {
            currentVizMode = mode;
            document.querySelectorAll(".p12-algo-tab-btn").forEach(btn => {
                const bMode = btn.getAttribute("data-mode");
                btn.classList.toggle("active", bMode === mode);
            });
            renderP12Canvas(mode);
        };

        function renderP12Canvas(mode) {
            mode = mode || currentVizMode || "knn";
            const canvasBox = document.getElementById("p12_canvas_box");
            if (!canvasBox) return;

            const isIris = (currentDataset === "iris");
            const samples = isIris ? irisSamples : studentSamples;

            let curX = 2;
            let curY = 4;
            let xMin = 0.5, xMax = 4.5;
            let yMin = 0, yMax = 20;
            let xLabel = "Study Time (1: <2h, 2: 2-5h, 3: 5-10h, 4: >10h)";
            let yLabel = "Academic Risk (Failures x 3.5 + Absences x 0.35)";

            if (isIris) {
                curX = parseFloat(document.getElementById("p12_in_petal_length")?.value || 4.3);
                curY = parseFloat(document.getElementById("p12_in_petal_width")?.value || 1.3);
                xMin = 0.8; xMax = 7.2;
                yMin = 0.0; yMax = 2.8;
                xLabel = "Petal Length (cm)";
                yLabel = "Petal Width (cm)";
            } else {
                const st = parseFloat(document.getElementById("p12_in_studytime")?.value || 2);
                const fa = parseFloat(document.getElementById("p12_in_failures")?.value || 0);
                const ab = parseFloat(document.getElementById("p12_in_absences")?.value || 4);
                curX = st;
                curY = Math.min(20, Math.max(0, (fa * 3.5) + (ab * 0.35)));
            }

            const svgW = 760;
            const svgH = 360;
            const padL = 70;
            const padR = 40;
            const padT = 40;
            const padB = 45;
            const plotW = svgW - padL - padR;
            const plotH = svgH - padT - padB;

            function toPx(x, y) {
                const px = padL + ((x - xMin) / (xMax - xMin)) * plotW;
                const py = (svgH - padB) - ((y - yMin) / (yMax - yMin)) * plotH;
                return [Math.round(px), Math.round(py)];
            }

            const [sPx, sPy] = toPx(curX, curY);

            // Compute distance to sample points
            const pointDistances = samples.map(p => {
                const [px, py] = toPx(p.x, p.y);
                const d = Math.hypot(px - sPx, py - sPy);
                return { ...p, px, py, d };
            }).sort((a, b) => a.d - b.d);

            let modeExtraSvg = "";
            let hudTitle = "";
            let hudDetail = "";

            if (mode === "knn") {
                const kVal = parseInt(document.getElementById("p12_knn_k")?.value || "5");
                const neighbors = pointDistances.slice(0, kVal);
                let passCount = 0;
                let failCount = 0;
                neighbors.forEach(n => {
                    if (n.label === "Pass" || n.label === "Setosa" || n.label === "Versicolor") passCount++;
                    else failCount++;
                });
                const predClass = isIris ? (passCount >= failCount ? "Versicolor" : "Virginica") : (passCount >= failCount ? "PASS" : "FAIL");
                const confPercent = Math.round((Math.max(passCount, failCount) / kVal) * 100);

                hudTitle = `k-NN Local Decision (k=${kVal})`;
                hudDetail = `${passCount} Pass vs ${failCount} Fail · Consensus: ${predClass} (${confPercent}%)`;

                // Concentric radar waves from student
                modeExtraSvg += `
                    <circle cx="${sPx}" cy="${sPy}" r="25" class="p12-radar-circle" stroke="#38bdf8" fill="none" opacity="0.8"/>
                    <circle cx="${sPx}" cy="${sPy}" r="50" class="p12-radar-circle" style="animation-delay: 0.8s;" stroke="#38bdf8" fill="none" opacity="0.6"/>
                    <circle cx="${sPx}" cy="${sPy}" r="80" class="p12-radar-circle" style="animation-delay: 1.6s;" stroke="#38bdf8" fill="none" opacity="0.4"/>
                `;

                // Connecting neighbor dashed lines
                neighbors.forEach((n, idx) => {
                    const lineColor = (n.label === "Pass" || n.label === "Setosa" || n.label === "Versicolor") ? "#34d399" : "#f87171";
                    modeExtraSvg += `
                        <line x1="${sPx}" y1="${sPy}" x2="${n.px}" y2="${n.py}" stroke="${lineColor}" stroke-width="1.8" stroke-dasharray="4,4" opacity="0.85"/>
                        <circle cx="${n.px}" cy="${n.py}" r="9" stroke="${lineColor}" stroke-width="2" fill="none" opacity="0.9">
                            <animate attributeName="r" values="7;12;7" dur="2s" repeatCount="indefinite" begin="${idx * 0.2}s"/>
                        </circle>
                    `;
                });
            } else if (mode === "tree") {
                const splitXVal = isIris ? 2.5 : 2.1;
                const splitYVal = isIris ? 1.7 : 8.5;
                const [splitPxX] = toPx(splitXVal, yMin);
                const [, splitPxY] = toPx(xMin, splitYVal);

                const inPass = isIris ? (curX > splitXVal && curY < splitYVal) : (curX >= splitXVal && curY <= splitYVal);
                hudTitle = "Decision Tree Orthogonal Splits";
                hudDetail = `Study ≥ ${splitXVal} & Risk ≤ ${splitYVal} → Rule Zone: ${inPass ? 'PASS Region' : 'FAIL Region'}`;

                // Background tinted partition boxes
                modeExtraSvg += `
                    <!-- Pass Zone -->
                    <rect x="${splitPxX}" y="${padT}" width="${(svgW - padR) - splitPxX}" height="${splitPxY - padT}" fill="#10b981" opacity="0.12" rx="4"/>
                    <!-- Fail Zones -->
                    <rect x="${padL}" y="${padT}" width="${splitPxX - padL}" height="${(svgH - padB) - padT}" fill="#ef4444" opacity="0.10" rx="4"/>
                    <rect x="${splitPxX}" y="${splitPxY}" width="${(svgW - padR) - splitPxX}" height="${(svgH - padB) - splitPxY}" fill="#ef4444" opacity="0.10" rx="4"/>

                    <!-- Partition lines -->
                    <line x1="${splitPxX}" y1="${padT}" x2="${splitPxX}" y2="${svgH - padB}" stroke="#fbbf24" stroke-width="2.5" stroke-dasharray="6,4"/>
                    <line x1="${padL}" y1="${splitPxY}" x2="${svgW - padR}" y2="${splitPxY}" stroke="#fbbf24" stroke-width="2.5" stroke-dasharray="6,4"/>

                    <text x="${splitPxX + 8}" y="${padT + 18}" fill="#fbbf24" font-size="11" font-weight="bold">Threshold: Study ≥ ${splitXVal}</text>
                    <text x="${padL + 10}" y="${splitPxY - 8}" fill="#fbbf24" font-size="11" font-weight="bold">Threshold: Risk ≤ ${splitYVal}</text>
                `;
            } else if (mode === "nb") {
                hudTitle = "Naive Bayes Gaussian Probabilities";
                hudDetail = "Class-Conditional Probability Densities enveloping Pass and Fail clusters";

                const [passCx, passCy] = toPx(isIris ? 4.8 : 3.2, isIris ? 1.4 : 3.0);
                const [failCx, failCy] = toPx(isIris ? 1.5 : 1.4, isIris ? 0.3 : 13.5);

                modeExtraSvg += `
                    <!-- Pass Density Ellipses -->
                    <ellipse cx="${passCx}" cy="${passCy}" rx="130" ry="55" transform="rotate(-12 ${passCx} ${passCy})" fill="#10b981" opacity="0.14" stroke="#10b981" stroke-width="2" class="p12-density-ellipse"/>
                    <ellipse cx="${passCx}" cy="${passCy}" rx="180" ry="80" transform="rotate(-12 ${passCx} ${passCy})" fill="none" stroke="#10b981" stroke-width="1.2" stroke-dasharray="5,4" opacity="0.5"/>
                    <text x="${passCx - 35}" y="${passCy}" fill="#34d399" font-size="11" font-weight="bold">Pass Cluster P(x|Pass)</text>

                    <!-- Fail Density Ellipses -->
                    <ellipse cx="${failCx}" cy="${failCy}" rx="100" ry="60" transform="rotate(18 ${failCx} ${failCy})" fill="#ef4444" opacity="0.14" stroke="#ef4444" stroke-width="2" class="p12-density-ellipse"/>
                    <ellipse cx="${failCx}" cy="${failCy}" rx="150" ry="90" transform="rotate(18 ${failCx} ${failCy})" fill="none" stroke="#ef4444" stroke-width="1.2" stroke-dasharray="5,4" opacity="0.5"/>
                    <text x="${failCx - 35}" y="${failCy}" fill="#f87171" font-size="11" font-weight="bold">Risk Cluster P(x|Fail)</text>

                    <!-- Likelihood vectors from student to centroids -->
                    <line x1="${sPx}" y1="${sPy}" x2="${passCx}" y2="${passCy}" stroke="#34d399" stroke-width="1.5" stroke-dasharray="3,3" opacity="0.7"/>
                    <line x1="${sPx}" y1="${sPy}" x2="${failCx}" y2="${failCy}" stroke="#f87171" stroke-width="1.5" stroke-dasharray="3,3" opacity="0.7"/>
                `;
            } else if (mode === "perceptron") {
                hudTitle = "Perceptron Linear Hyperplane";
                hudDetail = "Decision boundary w·x + b = 0 separating feature space into two half-spaces";

                // Line from top-left to bottom-right through boundary
                const [lineX1, lineY1] = toPx(isIris ? 1.0 : 1.2, isIris ? 2.6 : 19.0);
                const [lineX2, lineY2] = toPx(isIris ? 6.8 : 3.8, isIris ? 0.2 : 1.0);

                // Polygons for half spaces
                modeExtraSvg += `
                    <!-- Positive Half-Space (Pass) -->
                    <polygon points="${lineX1},${lineY1} ${svgW - padR},${padT} ${svgW - padR},${svgH - padB} ${lineX2},${lineY2}" fill="#10b981" opacity="0.10"/>
                    <!-- Negative Half-Space (Fail) -->
                    <polygon points="${padL},${padT} ${lineX1},${lineY1} ${lineX2},${lineY2} ${padL},${svgH - padB}" fill="#ef4444" opacity="0.10"/>

                    <!-- Hyperplane laser line -->
                    <line x1="${lineX1}" y1="${lineY1}" x2="${lineX2}" y2="${lineY2}" stroke="#38bdf8" stroke-width="3" class="p12-hyperplane-line"/>

                    <!-- Hyperplane formula text -->
                    <rect x="${lineX1 + 25}" y="${lineY1 + 10}" width="180" height="24" rx="4" fill="#0f172a" stroke="#38bdf8" stroke-width="1" opacity="0.9"/>
                    <text x="${lineX1 + 35}" y="${lineY1 + 26}" fill="#38bdf8" font-size="11" font-weight="bold">w₁·Study + w₂·Risk + b = 0</text>
                `;
            }

            // Grid lines & Axis ticks
            let gridSvg = "";
            const xTicks = isIris ? [1, 2, 3, 4, 5, 6, 7] : [1, 2, 3, 4];
            xTicks.forEach(tx => {
                const [gx] = toPx(tx, yMin);
                gridSvg += `
                    <line x1="${gx}" y1="${padT}" x2="${gx}" y2="${svgH - padB}" stroke="#334155" stroke-dasharray="3,3" opacity="0.6"/>
                    <line x1="${gx}" y1="${svgH - padB}" x2="${gx}" y2="${svgH - padB + 5}" stroke="#94a3b8" stroke-width="1.5"/>
                    <text x="${gx}" y="${svgH - padB + 18}" fill="#94a3b8" font-size="10" text-anchor="middle">${tx}${!isIris ? 'h' : ''}</text>
                `;
            });

            const yTicks = isIris ? [0.5, 1.0, 1.5, 2.0, 2.5] : [0, 5, 10, 15, 20];
            yTicks.forEach(ty => {
                const [, gy] = toPx(xMin, ty);
                gridSvg += `
                    <line x1="${padL}" y1="${gy}" x2="${svgW - padR}" y2="${gy}" stroke="#334155" stroke-dasharray="3,3" opacity="0.6"/>
                    <line x1="${padL - 5}" y1="${gy}" x2="${padL}" y2="${gy}" stroke="#94a3b8" stroke-width="1.5"/>
                    <text x="${padL - 10}" y="${gy + 3}" fill="#94a3b8" font-size="10" text-anchor="end">${ty}</text>
                `;
            });

            // Historical Data Points
            let pointsSvg = "";
            samples.forEach(p => {
                const [px, py] = toPx(p.x, p.y);
                const isPass = (p.label === "Pass" || p.label === "Setosa" || p.label === "Versicolor");
                const pColor = isPass ? "#10b981" : "#ef4444";
                const strokeColor = isPass ? "#065f46" : "#991b1b";
                pointsSvg += `
                    <circle cx="${px}" cy="${py}" r="5" fill="${pColor}" stroke="${strokeColor}" stroke-width="1" opacity="0.85">
                        <title>${p.label} (X: ${p.x}, Y: ${p.y})</title>
                    </circle>
                `;
            });

            // Student Avatar
            const studentSvg = `
                <g class="p12-student-marker" style="transform: translate(${sPx}px, ${sPy}px);">
                    <circle r="16" fill="#fbbf24" opacity="0.25"/>
                    <polygon points="0,-13 4,-4 13,-4 5,3 8,12 0,7 -8,12 -5,3 -13,-4 -4,-4" fill="#fbbf24" stroke="#ffffff" stroke-width="1.8"/>
                    <rect x="-48" y="16" width="96" height="20" rx="4" fill="#0f172a" stroke="#fbbf24" stroke-width="1.2" opacity="0.95"/>
                    <text x="0" y="30" fill="#fbbf24" font-size="10" font-weight="bold" text-anchor="middle">Evaluated Student</text>
                </g>
            `;

            // Top HUD Overlay
            const hudSvg = `
                <g transform="translate(${padL + 10}, ${padT + 10})">
                    <rect width="360" height="42" rx="6" fill="#0f172a" opacity="0.88" stroke="#334155" stroke-width="1"/>
                    <text x="12" y="18" fill="#38bdf8" font-size="12" font-weight="bold"><i class="fas fa-microchip"></i> ${hudTitle}</text>
                    <text x="12" y="33" fill="#cbd5e1" font-size="10">${hudDetail}</text>
                </g>
            `;

            const fullSvg = `
                <svg viewBox="0 0 ${svgW} ${svgH}" class="p12-svg-stage" xmlns="http://www.w3.org/2000/svg">
                    <defs>
                        <radialGradient id="gradP12Center" cx="50%" cy="50%" r="50%">
                            <stop offset="0%" stop-color="#1e293b" stop-opacity="1"/>
                            <stop offset="100%" stop-color="#0f172a" stop-opacity="1"/>
                        </radialGradient>
                    </defs>

                    <!-- Background -->
                    <rect width="${svgW}" height="${svgH}" fill="url(#gradP12Center)"/>

                    <!-- Grid & Axes -->
                    ${gridSvg}
                    <line x1="${padL}" y1="${svgH - padB}" x2="${svgW - padR}" y2="${svgH - padB}" stroke="#64748b" stroke-width="2"/>
                    <line x1="${padL}" y1="${padT}" x2="${padL}" y2="${svgH - padB}" stroke="#64748b" stroke-width="2"/>

                    <!-- Axis Labels -->
                    <text x="${padL + plotW / 2}" y="${svgH - 8}" fill="#94a3b8" font-size="11" font-weight="bold" text-anchor="middle">${xLabel}</text>
                    <text x="18" y="${padT + plotH / 2}" fill="#94a3b8" font-size="11" font-weight="bold" text-anchor="middle" transform="rotate(-90 18 ${padT + plotH / 2})">${yLabel}</text>

                    <!-- Algorithm Decision Boundaries & Animations -->
                    ${modeExtraSvg}

                    <!-- Historical Data Points -->
                    ${pointsSvg}

                    <!-- Current Student Avatar Star -->
                    ${studentSvg}

                    <!-- Live HUD info overlay -->
                    ${hudSvg}
                </svg>
            `;

            canvasBox.innerHTML = fullSvg;

            // Update legend extra text
            const legendExtra = document.getElementById("p12_viz_legend_extra");
            if (legendExtra) {
                if (mode === "knn") legendExtra.innerHTML = `<i class="fas fa-radar me-1"></i>Pulsing Radar Wave &amp; 5 Nearest Neighbors`;
                else if (mode === "tree") legendExtra.innerHTML = `<i class="fas fa-sitemap me-1"></i>Orthogonal Gini Partitions`;
                else if (mode === "nb") legendExtra.innerHTML = `<i class="fas fa-wave-square me-1"></i>Class Gaussian Density Ellipses`;
                else if (mode === "perceptron") legendExtra.innerHTML = `<i class="fas fa-slash me-1"></i>Linear Hyperplane (w·x + b = 0)`;
            }
        }

        function renderSinglePredictionResult(data) {
            const targetSection = document.getElementById("p12_single_pred_output");
            if (!targetSection) return;

            let html = `
                <div class="card p-3 border shadow-sm mt-3 bg-white">
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <h6 class="fw-bold mb-0 text-primary"><i class="fas fa-check-circle me-1"></i>Real-Time Prediction for Evaluated Record:</h6>
                        <span class="small text-muted">Multi-model consensus</span>
                    </div>
                    <div class="row g-3">
            `;

            data.sample_predictions.forEach(p => {
                const isPass = (p.predicted_class === "Pass" || p.predicted_class === "Setosa" || p.predicted_class === "Versicolor");
                const cardClass = isPass ? "pass" : "fail";
                const badgeColor = isPass ? "bg-success" : "bg-danger";

                html += `
                    <div class="col-md-3">
                        <div class="p12-pred-result-card ${cardClass} text-center">
                            <span class="badge bg-dark-subtle text-dark border small fw-bold">${p.model}</span>
                            <div class="my-2">
                                <span class="badge ${badgeColor} fs-6 px-3 py-1">${p.predicted_class}</span>
                            </div>
                            <small class="text-muted d-block" style="font-size:0.75rem;">
                                ${p.confidence ? `Confidence: <b>${p.confidence}%</b>` : 'Linear Hyperplane'}
                            </small>
                            ${p.probabilities && Object.keys(p.probabilities).length > 0 ? `
                                <div class="mt-2 pt-1 border-top" style="font-size:0.7rem; color:#64748b;">
                                    ${Object.entries(p.probabilities).map(([c, pr]) => `${c}: ${pr}%`).join(" | ")}
                                </div>
                            ` : ''}
                        </div>
                    </div>
                `;
            });

            html += `
                    </div>
                </div>
            `;
            targetSection.innerHTML = html;
        }

        window.loadP12Scenario = (scen) => {
            if (scen === 1) {
                // Standard Student 80/20
                document.getElementById("p12_dataset_select").value = "student";
                document.getElementById("p12_test_split").value = "0.20";
                document.getElementById("p12_seed").value = "42";
                document.getElementById("p12_knn_k").value = "5";
                document.getElementById("p12_tree_depth").value = "4";
                fetchAndSetupDataset("student");
            } else if (scen === 2) {
                // Iris 3-Class
                document.getElementById("p12_dataset_select").value = "iris";
                document.getElementById("p12_test_split").value = "0.20";
                document.getElementById("p12_seed").value = "42";
                document.getElementById("p12_knn_k").value = "5";
                document.getElementById("p12_tree_depth").value = "4";
                fetchAndSetupDataset("iris");
            } else if (scen === 3) {
                // Tuned k=7 & depth=3
                document.getElementById("p12_dataset_select").value = "student";
                document.getElementById("p12_test_split").value = "0.25";
                document.getElementById("p12_seed").value = "100";
                document.getElementById("p12_knn_k").value = "7";
                document.getElementById("p12_tree_depth").value = "3";
                fetchAndSetupDataset("student");
            }
        };

        window.resetP12Experiment = () => {
            window.loadP12Scenario(1);
        };
        window.resetP12 = window.resetP12Experiment;

        function renderP12Output(data) {
            const container = document.getElementById("p12_output_container");
            const benchmarks = data.model_benchmarks || [];

            let html = `
                <div class="d-flex flex-column gap-4">
                    <!-- Section 0: Animated UI Program Output (2D Feature Space & Decision Boundary Simulator) -->
                    <div class="p12-viz-canvas-wrap mb-4">
                        <div class="p12-viz-header">
                            <div class="d-flex align-items-center gap-2">
                                <span class="badge bg-primary px-2 py-1"><i class="fas fa-microchip me-1"></i>Animated ML Simulator</span>
                                <span class="fw-bold text-white small" id="p12_viz_title">2D Feature Space &amp; Decision Boundary Visualizer</span>
                            </div>
                            <div class="d-flex flex-wrap gap-1" id="p12_viz_tabs">
                                <button class="p12-algo-tab-btn active" data-mode="knn" onclick="window.setP12VizMode('knn')">
                                    <i class="fas fa-radar me-1"></i>k-NN Radar (k=5)
                                </button>
                                <button class="p12-algo-tab-btn" data-mode="tree" onclick="window.setP12VizMode('tree')">
                                    <i class="fas fa-sitemap me-1"></i>Decision Tree Splits
                                </button>
                                <button class="p12-algo-tab-btn" data-mode="nb" onclick="window.setP12VizMode('nb')">
                                    <i class="fas fa-wave-square me-1"></i>Naive Bayes Densities
                                </button>
                                <button class="p12-algo-tab-btn" data-mode="perceptron" onclick="window.setP12VizMode('perceptron')">
                                    <i class="fas fa-slash me-1"></i>Perceptron Hyperplane
                                </button>
                            </div>
                        </div>

                        <div class="p12-canvas-container" id="p12_canvas_box">
                            <!-- SVG canvas dynamically injected by renderP12Canvas() -->
                        </div>

                        <div class="p12-legend-bar d-flex flex-wrap justify-content-between align-items-center gap-3">
                            <div class="d-flex flex-wrap align-items-center gap-3 small">
                                <span><i class="fas fa-circle text-success me-1"></i>Passing Students (G3 &ge; 10)</span>
                                <span><i class="fas fa-circle text-danger me-1"></i>At-Risk Students (G3 &lt; 10)</span>
                                <span><i class="fas fa-star text-warning me-1"></i>Evaluated Student Profile</span>
                                <span id="p12_viz_legend_extra" class="text-info"></span>
                            </div>
                            <div class="small text-muted" id="p12_viz_status_tip">
                                <i class="fas fa-lightbulb me-1 text-warning"></i>Adjust Study Time &amp; Failures/Absences to watch the animated student star and decision boundaries react!
                            </div>
                        </div>
                    </div>

                    <!-- Section 1: Benchmark Comparison Table -->
                    <div class="card p-3 border shadow-sm bg-white">
                        <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
                            <div>
                                <h6 class="fw-bold mb-0 text-dark">
                                    <i class="fas fa-chart-line text-primary me-2"></i>1. Supervised Learning Performance Benchmark
                                </h6>
                                <small class="text-muted">
                                    Evaluated on identical test split (${data.test_samples} samples, ${Math.round(data.test_split_ratio * 100)}% holdout) · Target: <b>${data.target_column}</b>
                                </small>
                            </div>
                            <div>
                                <span class="best-model-pill"><i class="fas fa-crown"></i> Best: ${data.best_model_name} (F1: ${data.best_f1_score}%)</span>
                            </div>
                        </div>

                        <div class="table-responsive">
                            <table class="table table-bordered table-hover align-middle mb-0" style="font-size:0.85rem;">
                                <thead class="table-light">
                                    <tr>
                                        <th style="width:22%;">Algorithm Paradigm</th>
                                        <th style="width:18%;">Parameters</th>
                                        <th style="width:14%;">Test Accuracy</th>
                                        <th style="width:12%;">Precision</th>
                                        <th style="width:12%;">Recall</th>
                                        <th style="width:14%;">F1-Score</th>
                                        <th style="width:8%;">Latency</th>
                                    </tr>
                                </thead>
                                <tbody>
            `;

            benchmarks.forEach(m => {
                const isBest = (m.model_name === data.best_model_name);
                const rowBg = isBest ? "table-success-subtle border-success" : "";
                const accColor = m.accuracy >= 80 ? "#10b981" : m.accuracy >= 70 ? "#3b82f6" : "#f59e0b";
                const f1Color = m.f1_score >= 80 ? "#10b981" : m.f1_score >= 70 ? "#3b82f6" : "#f59e0b";

                html += `
                    <tr class="${rowBg}">
                        <td>
                            <b>${m.model_name}</b> ${isBest ? '<span class="badge bg-success ms-1">BEST</span>' : ''}
                            <small class="d-block text-muted" style="font-size:0.72rem;">${m.description}</small>
                        </td>
                        <td><code>${m.parameters}</code></td>
                        <td>
                            <div class="d-flex justify-content-between align-items-center">
                                <b>${m.accuracy}%</b>
                            </div>
                            <div class="metric-bar-container">
                                <div class="metric-bar-fill" style="width:${m.accuracy}%; background:${accColor};"></div>
                            </div>
                        </td>
                        <td>${m.precision}%</td>
                        <td>${m.recall}%</td>
                        <td>
                            <div class="d-flex justify-content-between align-items-center">
                                <b>${m.f1_score}%</b>
                            </div>
                            <div class="metric-bar-container">
                                <div class="metric-bar-fill" style="width:${m.f1_score}%; background:${f1Color};"></div>
                            </div>
                        </td>
                        <td>
                            <small class="text-muted d-block" style="font-size:0.72rem;">Train: ${m.train_time_ms} ms</small>
                            <small class="text-muted d-block" style="font-size:0.72rem;">Pred: ${m.pred_time_ms} ms</small>
                        </td>
                    </tr>
                `;
            });

            html += `
                                </tbody>
                            </table>
                        </div>
                    </div>

                    <!-- Section 2: Confusion Matrices for All Selected Algorithms -->
                    <div class="card p-3 border shadow-sm bg-white">
                        <h6 class="fw-bold mb-2 text-dark">
                            <i class="fas fa-th-large text-info me-2"></i>2. Confusion Matrices (Classification Error Breakdown)
                        </h6>
                        <small class="text-muted d-block mb-3">
                            Rows represent actual classes; columns represent predicted classes. Diagonal cells indicate correct classifications.
                        </small>

                        <div class="row g-3">
            `;

            const labels = data.class_labels || ["Class 0", "Class 1"];

            benchmarks.forEach(m => {
                const cm = m.confusion_matrix || [];
                html += `
                    <div class="col-md-6 col-lg-3">
                        <div class="border rounded p-2 bg-light h-100">
                            <div class="d-flex justify-content-between align-items-center mb-2">
                                <span class="fw-bold small">${m.model_name}</span>
                                <span class="badge bg-white text-muted border" style="font-size:0.65rem;">${m.accuracy}% Acc</span>
                            </div>
                            <table class="cm-matrix-grid">
                                <thead>
                                    <tr>
                                        <th style="background:#f8fafc; font-size:0.7rem;">Act \\ Pred</th>
                                        ${labels.map(l => `<th style="font-size:0.7rem;">${l}</th>`).join("")}
                                    </tr>
                                </thead>
                                <tbody>
                `;

                cm.forEach((row, rIdx) => {
                    html += `<tr><th style="background:#f8fafc; font-size:0.7rem;">${labels[rIdx] || rIdx}</th>`;
                    row.forEach((cnt, cIdx) => {
                        const isCorrect = (rIdx === cIdx);
                        const cellClass = isCorrect ? "cm-cell-correct" : "cm-cell-error";
                        html += `<td class="${cellClass}">${cnt}</td>`;
                    });
                    html += `</tr>`;
                });

                html += `
                                </tbody>
                            </table>
                        </div>
                    </div>
                `;
            });

            html += `
                        </div>
                    </div>

                    <!-- Section 3: Decision Tree Rules Explainability -->
                    ${data.tree_rules ? `
                        <div class="card p-3 border shadow-sm bg-white">
                            <div class="d-flex justify-content-between align-items-center mb-2">
                                <h6 class="fw-bold mb-0 text-dark">
                                    <i class="fas fa-sitemap text-warning me-2"></i>3. Decision Tree Explainability (Fitted Decision Rules)
                                </h6>
                                <span class="badge bg-warning-subtle text-warning-emphasis border border-warning">Interpretability</span>
                            </div>
                            <small class="text-muted d-block mb-2">
                                Unlike black-box neural networks, the Decision Tree explicitly details every feature threshold:
                            </small>
                            <div class="tree-rules-code">${data.tree_rules}</div>
                        </div>
                    ` : ''}

                    <!-- Section 4: Single-Sample Prediction Area -->
                    <div id="p12_single_pred_output"></div>

                    <!-- Section 5: Student Learning Observations -->
                    <div class="card p-3 border shadow-sm bg-light">
                        <h6 class="fw-bold text-dark mb-2"><i class="fas fa-lightbulb text-warning me-2"></i>Core Student Viva Observations:</h6>
                        <ul class="mb-0 small text-secondary" style="line-height:1.6;">
                            <li><b>k-NN (Instance-based):</b> Relies heavily on feature scaling (StandardScaler) because features with larger scales would otherwise dominate the Euclidean distance.</li>
                            <li><b>Decision Tree (Greedy Partitioning):</b> Scale-invariant and fully explainable; partitions features based on Gini Impurity to split high-risk and passing students.</li>
                            <li><b>Naive Bayes (Probabilistic):</b> Extremely fast training latency (~1-2 ms) using class-conditional Gaussian density assumptions.</li>
                            <li><b>Perceptron (Linear Threshold):</b> Establishes a separating hyperplane; demonstrates how linear models handle separable vs non-separable student data.</li>
                        </ul>
                    </div>
                </div>
            `;

            html = UIHelpers.sceneBanner(12, [
                { icon: "fa-graduation-cap", val: benchmarks.length, lbl: "Models" },
                { icon: "fa-trophy", val: data.best_model_name, lbl: "Best" },
                { icon: "fa-bullseye", val: `${data.best_f1_score}%`, lbl: "Top F1" }
            ]) + html;

            UIHelpers.setOutput(container, html);

            // Render animated 2D feature space canvas stage
            renderP12Canvas(currentVizMode);

            // Trigger default single prediction card
            window.runP12SinglePredict();
        }

        // Initialize with default Student Performance dataset
        fetchAndSetupDataset("student");
    }
};

