<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🏎️ Drag Racing: Streets</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            user-select: none;
        }
        body {
            background: #0a0a1a;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            font-family: 'Segoe UI', sans-serif;
            overflow: hidden;
        }
        #gameContainer {
            background: linear-gradient(180deg, #1a1a2e, #0a0a1a);
            border-radius: 20px;
            padding: 15px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.9);
            border: 1px solid #2a2a4e;
            max-width: 1000px;
            width: 100%;
        }
        canvas {
            display: block;
            border-radius: 10px;
            background: #0a0a1a;
            width: 100%;
            height: auto;
        }
        #topPanel {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 8px 15px;
            background: linear-gradient(180deg, #1a1a3e, #0f0f2e);
            border-radius: 10px 10px 0 0;
            color: white;
            font-size: 13px;
            border-bottom: 2px solid #e94560;
            flex-wrap: wrap;
            gap: 5px;
        }
        #topPanel .info {
            display: flex;
            gap: 12px;
            align-items: center;
            flex-wrap: wrap;
        }
        #topPanel .info span {
            background: rgba(255, 255, 255, 0.08);
            padding: 4px 12px;
            border-radius: 15px;
            font-weight: bold;
            font-size: 13px;
        }
        #topPanel .info .speed { color: #00ff88; }
        #topPanel .info .rpm { color: #ff6b6b; }
        #topPanel .info .gear { color: #ffd93d; background: rgba(255, 215, 0, 0.15); }
        #topPanel .info .distance { color: #74b9ff; }
        #topPanel .timer {
            font-size: 20px;
            font-weight: bold;
            color: #ffd93d;
            background: rgba(255, 215, 0, 0.1);
            padding: 4px 15px;
            border-radius: 10px;
            font-family: 'Courier New', monospace;
        }
        #controls {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 15px;
            background: linear-gradient(0deg, #0f0f2e, #1a1a3e);
            border-radius: 0 0 10px 10px;
            border-top: 2px solid #e94560;
            gap: 10px;
            flex-wrap: wrap;
        }
        .pedal-group {
            display: flex;
            gap: 12px;
        }
        .pedal {
            width: 70px;
            height: 70px;
            border-radius: 50%;
            border: 2px solid rgba(255, 255, 255, 0.2);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 11px;
            color: white;
            cursor: pointer;
            transition: all 0.08s;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.5);
            touch-action: none;
        }
        .pedal:active { transform: scale(0.9); }
        .pedal .icon { font-size: 24px; margin-bottom: 1px; }
        .pedal-gas {
            background: radial-gradient(circle at 30% 30%, #00ff88, #008844);
            box-shadow: 0 0 30px rgba(0, 255, 136, 0.2);
        }
        .pedal-gas:active { box-shadow: 0 0 60px rgba(0, 255, 136, 0.5); }
        .pedal-brake {
            background: radial-gradient(circle at 30% 30%, #ff6b6b, #cc0000);
            box-shadow: 0 0 30px rgba(255, 107, 107, 0.2);
        }
        .pedal-brake:active { box-shadow: 0 0 60px rgba(255, 107, 107, 0.5); }
        .gear-group {
            display: flex;
            gap: 8px;
            align-items: center;
            background: rgba(0, 0, 0, 0.3);
            padding: 8px 12px;
            border-radius: 12px;
            border: 1px solid rgba(255, 255, 255, 0.05);
        }
        .gear-btn {
            width: 48px;
            height: 48px;
            border-radius: 50%;
            border: 2px solid rgba(255, 255, 255, 0.2);
            background: rgba(255, 255, 255, 0.05);
            color: white;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.15s;
            display: flex;
            align-items: center;
            justify-content: center;
            touch-action: none;
        }
        .gear-btn:active { transform: scale(0.85); background: rgba(255, 255, 255, 0.15); }
        .gear-btn:hover { border-color: #ffd93d; }
        .gear-display {
            font-size: 26px;
            font-weight: bold;
            color: #ffd93d;
            min-width: 45px;
            text-align: center;
            background: rgba(0, 0, 0, 0.4);
            padding: 4px 12px;
            border-radius: 8px;
            border: 1px solid #ffd93d;
            font-family: 'Courier New', monospace;
        }
        #restartBtn {
            background: #e94560;
            color: white;
            border: none;
            padding: 8px 20px;
            border-radius: 10px;
            font-weight: bold;
            font-size: 13px;
            cursor: pointer;
            transition: all 0.3s;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        #restartBtn:hover { background: #ff6b81; transform: scale(1.05); }
        @media (max-width: 700px) {
            .pedal { width: 55px; height: 55px; font-size: 9px; }
            .pedal .icon { font-size: 18px; }
            .gear-btn { width: 40px; height: 40px; font-size: 14px; }
            .gear-display { font-size: 20px; min-width: 35px; padding: 3px 8px; }
            #topPanel .info span { font-size: 11px; padding: 3px 8px; }
            .timer { font-size: 16px; padding: 3px 10px; }
            #controls { padding: 8px 10px; }
        }
        @media (max-width: 500px) {
            .pedal { width: 45px; height: 45px; font-size: 7px; }
            .pedal .icon { font-size: 14px; }
            .gear-btn { width: 34px; height: 34px; font-size: 12px; }
            .gear-display { font-size: 16px; min-width: 28px; padding: 2px 6px; }
        }
    </style>
</head>
<body>

<div id="gameContainer">
    <div id="topPanel">
        <div class="info">
            <span class="speed">🏎️ <span id="speedDisplay">0</span> км/ч</span>
            <span class="rpm">⚡ <span id="rpmDisplay">0</span> RPM</span>
            <span class="gear">⚙️ <span id="gearDisplay">N</span></span>
            <span class="distance">📏 <span id="distDisplay">0</span> м</span>
        </div>
        <div class="timer" id="timerDisplay">00:00.00</div>
    </div>

    <canvas id="gameCanvas" width="1000" height="500"></canvas>

    <div id="controls">
        <div class="pedal-group">
            <div class="pedal pedal-gas" id="gasPedal">
                <span class="icon">⛽</span> ГАЗ
            </div>
            <div class="pedal pedal-brake" id="brakePedal">
                <span class="icon">🛑</span> ТОРМОЗ
            </div>
        </div>

        <div class="gear-group">
            <button class="gear-btn" id="gearDown">⬇</button>
            <div class="gear-display" id="gearDisplay2">N</div>
            <button class="gear-btn" id="gearUp">⬆</button>
        </div>

        <button id="restartBtn">🔄 Рестарт</button>
    </div>
</div>

<script>
    const canvas = document.getElementById('gameCanvas');
    const ctx = canvas.getContext('2d');

    const speedDisplay = document.getElementById('speedDisplay');
    const rpmDisplay = document.getElementById('rpmDisplay');
    const gearDisplay = document.getElementById('gearDisplay');
    const gearDisplay2 = document.getElementById('gearDisplay2');
    const distDisplay = document.getElementById('distDisplay');
    const timerDisplay = document.getElementById('timerDisplay');

    // ========== РИСОВАНИЕ МАШИНЫ ==========
    function drawCar(ctx, x, y, color, isPlayer, wheelRotation, flameIntensity, name, showAI) {
        ctx.save();
        ctx.translate(x, y);

        ctx.shadowColor = 'rgba(0,0,0,0.5)';
        ctx.shadowBlur = 20;
        ctx.shadowOffsetY = 6;

        const bodyGrad = ctx.createLinearGradient(0, -20, 0, 20);
        if (isPlayer) {
            bodyGrad.addColorStop(0, '#ff4444');
            bodyGrad.addColorStop(0.5, color);
            bodyGrad.addColorStop(1, '#cc0033');
        } else {
            bodyGrad.addColorStop(0, '#33cccc');
            bodyGrad.addColorStop(0.5, color);
            bodyGrad.addColorStop(1, '#0088bb');
        }

        ctx.shadowColor = isPlayer ? 'rgba(255,50,50,0.3)' : 'rgba(0,200,255,0.3)';
        ctx.shadowBlur = 30;

        ctx.beginPath();
        ctx.moveTo(55, -8);
        ctx.quadraticCurveTo(50, -14, 40, -16);
        ctx.lineTo(20, -18);
        ctx.quadraticCurveTo(15, -22, 8, -20);
        ctx.quadraticCurveTo(0, -24, -8, -22);
        ctx.quadraticCurveTo(-15, -24, -22, -20);
        ctx.lineTo(-40, -18);
        ctx.quadraticCurveTo(-50, -16, -55, -10);
        ctx.quadraticCurveTo(-55, 10, -45, 12);
        ctx.quadraticCurveTo(-30, 14, -15, 12);
        ctx.quadraticCurveTo(0, 14, 15, 12);
        ctx.quadraticCurveTo(30, 14, 45, 12);
        ctx.quadraticCurveTo(55, 10, 55, -8);
        ctx.closePath();

        ctx.fillStyle = bodyGrad;
        ctx.fill();
        ctx.strokeStyle = 'rgba(255,255,255,0.1)';
        ctx.lineWidth = 1.5;
        ctx.stroke();

        ctx.shadowBlur = 0;

        ctx.fillStyle = 'rgba(100, 200, 255, 0.25)';
        ctx.strokeStyle = 'rgba(255,255,255,0.1)';
        ctx.lineWidth = 1;

        ctx.beginPath();
        ctx.moveTo(38, -17);
        ctx.lineTo(20, -20);
        ctx.lineTo(20, -4);
        ctx.lineTo(38, -6);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(18, -20);
        ctx.lineTo(-10, -18);
        ctx.lineTo(-10, -4);
        ctx.lineTo(18, -4);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(-12, -18);
        ctx.lineTo(-30, -16);
        ctx.lineTo(-30, -6);
        ctx.lineTo(-12, -4);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        ctx.shadowBlur = 15;
        ctx.fillStyle = '#ffdd44';
        ctx.shadowColor = '#ffdd44';
        ctx.beginPath();
        ctx.arc(52, -4, 4, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = '#ffdd88';
        ctx.shadowColor = '#ffdd88';
        ctx.shadowBlur = 8;
        ctx.beginPath();
        ctx.arc(48, 4, 2.5, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = '#ff3333';
        ctx.shadowColor = '#ff3333';
        ctx.shadowBlur = 10;
        ctx.beginPath();
        ctx.arc(-52, -4, 3.5, 0, Math.PI * 2);
        ctx.fill();

        ctx.shadowBlur = 0;

        ctx.strokeStyle = 'rgba(255,255,255,0.08)';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(-35, -14);
        ctx.lineTo(-35, 10);
        ctx.stroke();
        ctx.fillStyle = 'rgba(255,255,255,0.2)';
        ctx.fillRect(-25, -8, 15, 2);

        ctx.shadowBlur = 12;
        ctx.shadowColor = 'rgba(0,0,0,0.5)';

        ctx.save();
        ctx.translate(-30, 12);
        ctx.rotate(wheelRotation);
        ctx.beginPath();
        ctx.arc(0, 0, 11, 0, Math.PI * 2);
        ctx.fillStyle = '#1a1a2e';
        ctx.fill();
        ctx.strokeStyle = '#333';
        ctx.lineWidth = 2;
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(0, 0, 5.5, 0, Math.PI * 2);
        ctx.fillStyle = '#888';
        ctx.fill();
        for (let i = 0; i < 5; i++) {
            const a = i * 72 + wheelRotation;
            ctx.beginPath();
            ctx.moveTo(0, 0);
            ctx.lineTo(Math.cos(a) * 8.5, Math.sin(a) * 8.5);
            ctx.strokeStyle = '#aaa';
            ctx.lineWidth = 1.5;
            ctx.stroke();
        }
        ctx.restore();

        ctx.save();
        ctx.translate(30, 12);
        ctx.rotate(wheelRotation);
        ctx.beginPath();
        ctx.arc(0, 0, 11, 0, Math.PI * 2);
        ctx.fillStyle = '#1a1a2e';
        ctx.fill();
        ctx.strokeStyle = '#333';
        ctx.lineWidth = 2;
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(0, 0, 5.5, 0, Math.PI * 2);
        ctx.fillStyle = '#888';
        ctx.fill();
        for (let i = 0; i < 5; i++) {
            const a = i * 72 + wheelRotation;
            ctx.beginPath();
            ctx.moveTo(0, 0);
            ctx.lineTo(Math.cos(a) * 8.5, Math.sin(a) * 8.5);
            ctx.strokeStyle = '#aaa';
            ctx.lineWidth = 1.5;
            ctx.stroke();
        }
        ctx.restore();

        ctx.shadowBlur = 0;

        if (flameIntensity > 0.05 && isPlayer) {
            const flameLen = 10 + flameIntensity * 30 + Math.random() * 8;
            const grad2 = ctx.createLinearGradient(
                -55 - flameLen, 0,
                -55, 0
            );
            grad2.addColorStop(0, 'rgba(255,200,50,0)');
            grad2.addColorStop(0.15, 'rgba(255,200,50,' + (flameIntensity * 0.5) + ')');
            grad2.addColorStop(0.4, 'rgba(255,100,0,' + (flameIntensity * 0.7) + ')');
            grad2.addColorStop(0.7, 'rgba(255,50,0,' + (flameIntensity * 0.5) + ')');
            grad2.addColorStop(1, 'rgba(255,0,0,0)');

            ctx.beginPath();
            ctx.moveTo(-55, -3);
            const wave = Math.sin(Date.now() * 0.025) * 2;
            ctx.quadraticCurveTo(
                -55 - flameLen * 0.5, wave - 2,
                -55 - flameLen, wave
            );
            ctx.quadraticCurveTo(
                -55 - flameLen * 0.5, wave + 2,
                -55, 3
            );
            ctx.fillStyle = grad2;
            ctx.fill();

            if (flameIntensity > 0.5) {
                for (let i = 0; i < 3; i++) {
                    const sx = -55 - Math.random() * flameLen * 0.4;
                    const sy = (Math.random() - 0.5) * 8;
                    ctx.fillStyle = 'rgba(255,200,100,' + (Math.random() * 0.4) + ')';
                    ctx.fillRect(sx, sy, 2 + Math.random() * 2, 2 + Math.random() * 2);
                }
            }
        }

        ctx.fillStyle = 'rgba(255,255,255,0.9)';
        ctx.font = 'bold 11px Arial';
        ctx.textAlign = 'center';
        ctx.fillText(name, 0, 32);

        if (showAI) {
            ctx.fillStyle = 'rgba(255,255,255,0.4)';
            ctx.font = '9px Arial';
            ctx.fillText('🤖 AI', 0, 44);
        }

        ctx.restore();
    }

    // ========== ИГРА ==========
    class Game {
        constructor() {
            this.playerX = 200;
            this.playerY = 280;
            this.aiX = 200;
            this.aiY = 180;

            this.playerSpeed = 0;
            this.aiSpeed = 0;
            this.playerDistance = 0;
            this.aiDistance = 0;
            this.maxSpeed = 350;
            this.finishLine = 1000;

            this.gear = 0;
            this.gears = [
                { ratio: 0, name: 'N' },
                { ratio: 4.0, name: '1' },
                { ratio: 3.0, name: '2' },
                { ratio: 2.2, name: '3' },
                { ratio: 1.6, name: '4' },
                { ratio: 1.2, name: '5' },
                { ratio: 0.9, name: '6' }
            ];
            this.rpm = 800;
            this.maxRPM = 7500;
            this.idleRPM = 800;

            this.isAccelerating = false;
            this.isBraking = false;

            this.wheelRotation = 0;
            this.flameIntensity = 0;

            this.running = false;
            this.finished = false;
            this.startTime = 0;
            this.elapsedTime = 0;
            this.bestTime = localStorage.getItem('dragBestTime') || null;
            this.countdown = 3;
            this.countdownTimer = 0;
            this.gameState = 'ready';
            this.win = false;

            this.aiGear = 0;
            this.aiRPM = 800;
            this.aiWheelRotation = 0;
            this.aiFlameIntensity = 0;
            this.aiReactionDelay = 0.2 + Math.random() * 0.3;
            this.aiMaxSpeed = 200 + Math.random() * 80;

            this.roadOffset = 0;

            this.setupControls();
            this.lastTime = 0;
            this.animate();
        }

        setupControls() {
            const gasPedal = document.getElementById('gasPedal');
            const brakePedal = document.getElementById('brakePedal');

            const startGas = (e) => {
                e.preventDefault();
                this.isAccelerating = true;
                gasPedal.style.transform = 'scale(0.9)';
            };
            const stopGas = (e) => {
                e.preventDefault();
                this.isAccelerating = false;
                gasPedal.style.transform = 'scale(1)';
            };
            const startBrake = (e) => {
                e.preventDefault();
                this.isBraking = true;
                brakePedal.style.transform = 'scale(0.9)';
            };
            const stopBrake = (e) => {
                e.preventDefault();
                this.isBraking = false;
                brakePedal.style.transform = 'scale(1)';
            };

            gasPedal.addEventListener('mousedown', startGas);
            gasPedal.addEventListener('mouseup', stopGas);
            gasPedal.addEventListener('mouseleave', stopGas);
            gasPedal.addEventListener('touchstart', startGas);
            gasPedal.addEventListener('touchend', stopGas);
            gasPedal.addEventListener('touchcancel', stopGas);

            brakePedal.addEventListener('mousedown', startBrake);
            brakePedal.addEventListener('mouseup', stopBrake);
            brakePedal.addEventListener('mouseleave', stopBrake);
            brakePedal.addEventListener('touchstart', startBrake);
            brakePedal.addEventListener('touchend', stopBrake);
            brakePedal.addEventListener('touchcancel', stopBrake);

            document.getElementById('gearUp').addEventListener('click', () => {
                if (this.gear < this.gears.length - 1) {
                    this.gear++;
                    this.rpm = Math.max(this.idleRPM, this.rpm * 0.75);
                    this.updateGearDisplay();
                }
            });
            document.getElementById('gearDown').addEventListener('click', () => {
                if (this.gear > 0) {
                    this.gear--;
                    this.rpm = Math.min(this.maxRPM, this.rpm * 1.3);
                    this.updateGearDisplay();
                }
            });

            document.addEventListener('keydown', (e) => {
                if (e.key === 'ArrowUp' || e.key === 'w') this.isAccelerating = true;
                if (e.key === 'ArrowDown' || e.key === 's') this.isBraking = true;
                if (e.key === 'ArrowRight' || e.key === 'e') {
                    if (this.gear < this.gears.length - 1) {
                        this.gear++;
                        this.rpm = Math.max(this.idleRPM, this.rpm * 0.75);
                        this.updateGearDisplay();
                    }
                }
                if (e.key === 'ArrowLeft' || e.key === 'q') {
                    if (this.gear > 0) {
                        this.gear--;
                        this.rpm = Math.min(this.maxRPM, this.rpm * 1.3);
                        this.updateGearDisplay();
                    }
                }
                if (e.key === 'r' || e.key === 'R') this.restart();
                if (e.key === ' ' && this.gameState === 'ready') this.startCountdown();
                if (e.key === ' ' && this.gameState === 'finished') this.restart();
            });
            document.addEventListener('keyup', (e) => {
                if (e.key === 'ArrowUp' || e.key === 'w') this.isAccelerating = false;
                if (e.key === 'ArrowDown' || e.key === 's') this.isBraking = false;
            });

            document.getElementById('restartBtn').addEventListener('click', () => this.restart());
        }

        startCountdown() {
            if (this.gameState === 'racing') return;
            this.gameState = 'countdown';
            this.countdown = 3;
            this.countdownTimer = 0;
            this.startTime = 0;
            this.running = false;
            this.playerDistance = 0;
            this.aiDistance = 0;
            this.playerSpeed = 0;
            this.aiSpeed = 0;
            this.gear = 1;
            this.aiGear = 1;
            this.rpm = 800;
            this.aiRPM = 800;
            this.roadOffset = 0;
            this.aiX = 200;
            this.aiReactionDelay = 0.2 + Math.random() * 0.3;
            this.aiMaxSpeed = 200 + Math.random() * 80;
            this.updateGearDisplay();
        }

        restart() {
            this.playerSpeed = 0;
            this.aiSpeed = 0;
            this.playerDistance = 0;
            this.aiDistance = 0;
            this.finished = false;
            this.elapsedTime = 0;
            this.gameState = 'ready';
            this.running = false;
            this.win = false;
            this.gear = 0;
            this.rpm = 800;
            this.aiGear = 0;
            this.aiRPM = 800;
            this.roadOffset = 0;
            this.wheelRotation = 0;
            this.aiWheelRotation = 0;
            this.flameIntensity = 0;
            this.aiFlameIntensity = 0;
            this.aiX = 200;
            this.updateGearDisplay();
            this.updateUI();
            timerDisplay.textContent = '00:00.00';
        }

        updateGearDisplay() {
            const name = this.gears[this.gear].name;
            gearDisplay.textContent = name;
            gearDisplay2.textContent = name;
        }

        updateUI() {
            speedDisplay.textContent = Math.round(this.playerSpeed);
            rpmDisplay.textContent = Math.round(this.rpm);
            distDisplay.textContent = Math.round(this.playerDistance);
        }

        updatePlayer(dt) {
            const gearRatio = this.gears[this.gear].ratio;

            if (gearRatio > 0) {
                this.rpm = this.playerSpeed * gearRatio * 5 + this.idleRPM;
            } else {
                this.rpm = this.idleRPM;
            }
            this.rpm = Math.max(this.idleRPM, Math.min(this.maxRPM, this.rpm));

            const rpmFactor = this.rpm / this.maxRPM;
            const power = 1.6 * Math.sin(rpmFactor * Math.PI) * 1.5;

            let accel = 0;
            if (this.isAccelerating && gearRatio > 0) {
                const gearEfficiency = Math.max(0.1, 1 - (this.playerSpeed / this.maxSpeed) * 0.7);
                accel = power * gearRatio * 70 * gearEfficiency * 0.45;
            }

            if (this.isBraking) {
                accel = -this.playerSpeed * 0.7 - 50;
            }

            const drag = this.playerSpeed * 0.008;
            const friction = this.playerSpeed * 0.018;

            this.playerSpeed += (accel - drag - friction) * dt * 0.5;

            if (this.playerSpeed < 0) this.playerSpeed = 0;
            if (this.playerSpeed > this.maxSpeed) this.playerSpeed = this.maxSpeed;

            this.playerDistance += this.playerSpeed * dt * 0.1;
            if (this.playerDistance > this.finishLine) this.playerDistance = this.finishLine;

            this.wheelRotation += this.playerSpeed * dt * 0.35;

            if (this.isAccelerating && this.playerSpeed > 15 && gearRatio > 0) {
                this.flameIntensity = Math.min(1, this.flameIntensity + 0.12);
            } else {
                this.flameIntensity *= 0.95;
            }
        }

        updateAI(dt) {
            if (this.aiReactionDelay > 0) {
                this.aiReactionDelay -= dt;
                this.aiSpeed *= 0.95;
                return;
            }

            const targetSpeed = this.aiMaxSpeed;

            if (this.aiRPM > 6200 && this.aiGear < this.gears.length - 1) {
                this.aiGear++;
                this.aiRPM = Math.max(this.idleRPM, this.aiRPM * 0.75);
            }
            if (this.aiRPM < 1500 && this.aiGear > 1) {
                this.aiGear--;
                this.aiRPM = Math.min(this.maxRPM, this.aiRPM * 1.3);
            }

            const gearRatio = this.gears[this.aiGear].ratio;
            if (gearRatio > 0) {
                this.aiRPM = this.aiSpeed * gearRatio * 5 + this.idleRPM;
            } else {
                this.aiRPM = this.idleRPM;
            }
            this.aiRPM = Math.max(this.idleRPM, Math.min(this.maxRPM, this.aiRPM));

            const diff = targetSpeed - this.aiSpeed;
            let aiAccel = 0;
            if (diff > 10 && gearRatio > 0) {
                const rpmFactor = this.aiRPM / this.maxRPM;
                const power = 1.6 * Math.sin(rpmFactor * Math.PI) * 1.5;
                const gearEfficiency = Math.max(0.1, 1 - (this.aiSpeed / this.maxSpeed) * 0.7);
                aiAccel = power * gearRatio * 70 * gearEfficiency * 0.45;
            }

            if (this.aiSpeed > targetSpeed + 10) {
                aiAccel = -this.aiSpeed * 0.5 - 30;
            }

            const drag = this.aiSpeed * 0.008;
            const friction = this.aiSpeed * 0.018;

            this.aiSpeed += (aiAccel - drag - friction) * dt * 0.5;

            if (this.aiSpeed < 0) this.aiSpeed = 0;
            if (this.aiSpeed > this.maxSpeed) this.aiSpeed = this.maxSpeed;

            this.aiDistance += this.aiSpeed * dt * 0.1;
            if (this.aiDistance > this.finishLine) this.aiDistance = this.finishLine;

            this.aiWheelRotation += this.aiSpeed * dt * 0.35;

            if (this.aiSpeed > 15 && gearRatio > 0) {
                this.aiFlameIntensity = Math.min(1, this.aiFlameIntensity + 0.08);
            } else {
                this.aiFlameIntensity *= 0.95;
            }

            const speedDiff = (this.aiSpeed - this.playerSpeed) * 0.5;
            this.aiX += speedDiff * dt * 0.5;

            if (this.aiX > 700) this.aiX = 700;
            if (this.aiX < -100) this.aiX = -100;
        }

        update(dt) {
            if (dt > 0.05) dt = 0.05;

            if (this.gameState === 'countdown') {
                this.countdownTimer += dt;
                if (this.countdownTimer > 1) {
                    this.countdownTimer = 0;
                    this.countdown--;
                    if (this.countdown <= 0) {
                        this.gameState = 'racing';
                        this.running = true;
                        this.startTime = performance.now();
                        this.playerSpeed = 0;
                        this.aiSpeed = 0;
                        this.gear = 1;
                        this.aiGear = 1;
                        this.updateGearDisplay();
                    }
                }
                return;
            }

            if (this.gameState !== 'racing') return;

            this.updatePlayer(dt);
            this.updateAI(dt);

            this.roadOffset += this.playerSpeed * dt * 0.5;

            if (!this.finished) {
                if (this.playerDistance >= this.finishLine || this.aiDistance >= this.finishLine) {
                    this.finished = true;
                    this.running = false;
                    this.gameState = 'finished';
                    this.elapsedTime = (performance.now() - this.startTime) / 1000;

                    if (this.playerDistance >= this.finishLine && this.aiDistance >= this.finishLine) {
                        const pTime = this.elapsedTime;
                        const aTime = (performance.now() - this.startTime) / 1000;
                        this.win = pTime < aTime;
                    } else if (this.playerDistance >= this.finishLine) {
                        this.win = true;
                    } else {
                        this.win = false;
                    }

                    if (this.win && (!this.bestTime || this.elapsedTime < this.bestTime)) {
                        this.bestTime = this.elapsedTime;
                        localStorage.setItem('dragBestTime', this.bestTime);
                    }
                }
            }

            this.updateUI();
            if (this.running) {
                const elapsed = (performance.now() - this.startTime) / 1000;
                const min = Math.floor(elapsed / 60);
                const sec = Math.floor(elapsed % 60);
                const cs = Math.floor((elapsed % 1) * 100);
                timerDisplay.textContent =
                    String(min).padStart(2, '0') + ':' + String(sec).padStart(2, '0') + '.' + String(cs).padStart(2, '0');
            }
        }

        draw() {
            const W = canvas.width;
            const H = canvas.height;

            // Небо
            const sky = ctx.createLinearGradient(0, 0, 0, H * 0.35);
            sky.addColorStop(0, '#0a0a2e');
            sky.addColorStop(0.5, '#1a1a4e');
            sky.addColorStop(1, '#0a0a1a');
            ctx.fillStyle = sky;
            ctx.fillRect(0, 0, W, H * 0.35);

            // Звёзды
            for (let i = 0; i < 50; i++) {
                const sx = (i * 173 + 42 + this.roadOffset * 0.02) % W;
                const sy = (i * 97 + 13) % (H * 0.3);
                const b = 0.2 + Math.sin(i * 2.3 + Date.now() * 0.0005) * 0.2;
                ctx.fillStyle = 'rgba(255,255,255,' + b + ')';
                ctx.fillRect(sx, sy, 1.5, 1.5);
            }

            // Горизонт
            ctx.fillStyle = '#1a1a3e';
            ctx.fillRect(0, H * 0.33, W, 2);

            // Город
            for (let i = 0; i < 15; i++) {
                const bx = i * 75 + 10 - (this.roadOffset * 0.4) % 75;
                const bh = 15 + Math.sin(i * 1.7) * 12 + 15;
                const bw = 25 + Math.sin(i * 2.3) * 10 + 20;
                ctx.fillStyle = 'rgba(25,25,50,' + (0.3 + Math.sin(i) * 0.1) + ')';
                ctx.fillRect(bx, H * 0.33 - bh, bw, bh);
                for (let wy = 0; wy < bh - 8; wy += 7) {
                    for (let wx = 0; wx < bw - 4; wx += 9) {
                        if (Math.random() > 0.3) {
                            ctx.fillStyle = 'rgba(255,200,100,' + (0.1 + Math.random() * 0.1) + ')';
                            ctx.fillRect(bx + 3 + wx, H * 0.33 - bh + 4 + wy, 3, 3);
                        }
                    }
                }
            }

            // Дорога
            const roadY = H * 0.37;
            const roadH = H * 0.55;

            const roadGrad = ctx.createLinearGradient(0, roadY, 0, roadY + roadH);
            roadGrad.addColorStop(0, '#1a1a2e');
            roadGrad.addColorStop(0.3, '#222244');
            roadGrad.addColorStop(0.7, '#222244');
            roadGrad.addColorStop(1, '#1a1a2e');
            ctx.fillStyle = roadGrad;
            ctx.fillRect(0, roadY, W, roadH);

            // Разметка
            ctx.fillStyle = 'rgba(255,255,255,0.15)';
            ctx.fillRect(10, roadY + 8, W - 20, 3);
            ctx.fillRect(10, roadY + roadH - 12, W - 20, 3);

            const lineOffset = -(this.roadOffset * 0.8) % 80;
            ctx.fillStyle = 'rgba(255,255,255,0.2)';
            for (let i = -3; i < 20; i++) {
                const lx = W * 0.1 + i * 80 + lineOffset;
                if (lx > 10 && lx < W - 10) {
                    ctx.fillRect(lx, roadY + roadH / 2 - 10, 40, 20);
                }
            }

            // Финиш
            const finishX = 200 + (this.finishLine - this.playerDistance) * 0.8;
            if (finishX > 50 && finishX < W - 50) {
                for (let i = 0; i < 12; i++) {
                    ctx.fillStyle = i % 2 === 0 ? 'rgba(255,255,255,0.2)' : 'rgba(0,0,0,0.2)';
                    ctx.fillRect(finishX + i * 8, roadY + 5, 8, roadH - 10);
                }
                ctx.fillStyle = 'rgba(255,215,0,0.5)';
                ctx.font = 'bold 26px Arial';
                ctx.textAlign = 'center';
                ctx.fillText('🏁', finishX + 48, roadY + 45);
            }

            // Машины
            drawCar(ctx, this.playerX, this.playerY, '#ff4444', true, this.wheelRotation, this.flameIntensity, '🏎️ DRAG', false);
            drawCar(ctx, this.aiX, this.aiY, '#00aaff', false, this.aiWheelRotation, this.aiFlameIntensity, '🤖 RIVAL', true);

            // Информация
            ctx.fillStyle = 'rgba(255,255,255,0.1)';
            ctx.font = '12px Arial';
            ctx.textAlign = 'left';
            ctx.fillText('📏 ' + Math.round(this.playerDistance) + 'м / ' + this.finishLine + 'м', 15, roadY + roadH - 15);
            ctx.textAlign = 'right';
            ctx.fillText('📏 ' + Math.round(this.aiDistance) + 'м / ' + this.finishLine + 'м', W - 15, roadY + roadH - 15);

            // Счётчик
            if (this.gameState === 'countdown') {
                ctx.fillStyle = 'rgba(0,0,0,0.7)';
                ctx.fillRect(W / 2 - 70, H / 2 - 70, 140, 140);
                ctx.fillStyle = this.countdown > 0 ? '#ffd93d' : '#00ff88';
                ctx.font = 'bold 70px Arial';
                ctx.textAlign = 'center';
                ctx.textBaseline = 'middle';
                ctx.fillText(this.countdown > 0 ? this.countdown : 'GO!', W / 2, H / 2);
                ctx.textBaseline = 'alphabetic';
            }

            // Результат
            if (this.gameState === 'finished') {
                ctx.fillStyle = 'rgba(0,0,0,0.85)';
                ctx.fillRect(W / 2 - 200, H / 2 - 120, 400, 240);
                ctx.fillStyle = '#fff';
                ctx.font = 'bold 34px Arial';
                ctx.textAlign = 'center';
                ctx.textBaseline = 'middle';

                if (this.win) {
                    ctx.fillStyle = '#00ff88';
                    ctx.fillText('🏆 ПОБЕДА!', W / 2, H / 2 - 65);
                } else {
                    ctx.fillStyle = '#ff6b6b';
                    ctx.fillText('💔 ПОРАЖЕНИЕ', W / 2, H / 2 - 65);
                }

                ctx.fillStyle = '#fff';
                ctx.font = '20px Arial';
                ctx.fillText('Время: ' + timerDisplay.textContent, W / 2, H / 2 - 10);

                if (this.bestTime) {
                    const bm = Math.floor(this.bestTime / 60);
                    const bs = Math.floor(this.bestTime % 60);
                    const bc = Math.floor((this.bestTime % 1) * 100);
                    ctx.fillStyle = '#ffd93d';
                    ctx.font = '15px Arial';
                    ctx.fillText(
                        '🏆 Рекорд: ' + String(bm).padStart(2, '0') + ':' + String(bs).padStart(2, '0') + '.' + String(bc).padStart(2, '0'),
                        W / 2, H / 2 + 45
                    );
                }

                ctx.fillStyle = '#aaa';
                ctx.font = '13px Arial';
                ctx.fillText('Нажмите R или кнопку Рестарт', W / 2, H / 2 + 90);
                ctx.textBaseline = 'alphabetic';
            }

            // Передача
            ctx.fillStyle = 'rgba(0,0,0,0.3)';
            ctx.fillRect(W - 90, 10, 80, 48);
            ctx.fillStyle = '#ffd93d';
            ctx.font = '12px Arial';
            ctx.textAlign = 'center';
            ctx.fillText('ПЕРЕДАЧА', W - 50, 28);
            ctx.fillStyle = '#fff';
            ctx.font = 'bold 24px Arial';
            ctx.fillText(this.gears[this.gear].name, W - 50, 52);
        }

        animate() {
            const now = performance.now();
            const dt = this.lastTime ? Math.min((now - this.lastTime) / 1000, 0.05) : 0.016;
            this.lastTime = now;

            this.update(dt);
            this.draw();

            requestAnimationFrame(() => this.animate());
        }
    }

    const game = new Game();

    console.log('🏎️ Drag Racing: Streets');
    console.log('Управление:');
    console.log('  ГАЗ: ЛКМ на педали / W / ↑');
    console.log('  ТОРМОЗ: ПКМ на педали / S / ↓');
    console.log('  ПОВЫСИТЬ ПЕРЕДАЧУ: E / →');
    console.log('  ПОНИЗИТЬ ПЕРЕДАЧУ: Q / ←');
    console.log('  РЕСТАРТ: R');
    console.log('  СТАРТ: ПРОБЕЛ');
</script>

</body>
</html>