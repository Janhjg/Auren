from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from Game.main import bootstrap_simulation
from Game.systems.economy import EconomySystem
import threading
import time

app = Flask(__name__)
app.config['SECRET_KEY'] = 'auren_secret_key'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# Global Simulation state
engine, metrics = bootstrap_simulation()
engine.tick_delay = 0.05  # 50ms per tick = 20 ticks per second (Fast but observable)
sim_thread = None

def get_full_state(eng):
    economy_sys = next(s for s in eng.systems if isinstance(s, EconomySystem))
    return {
        "time": {
            "day": eng.time.day,
            "tick": eng.time.tick,
            "phase": eng.time.get_phase()
        },
        "economy": {
            "p_trigo": round(economy_sys.p_trigo, 2),
            "p_pan": round(economy_sys.p_pan_retail, 2)
        },
        "agents": [a.to_dict() for a in eng.agents]
    }

def simulation_loop():
    print("Starting Simulation Thread...")
    
    def on_tick(eng):
        # Broadcast the current state to all connected clients
        socketio.emit('state_update', get_full_state(eng))

    engine.on_tick_callback = on_tick
    engine.run(max_ticks=5500) # Run for 10 days
    print("Simulation Thread Finished.")

@app.route('/')
def index():
    return render_template('dashboard.html')

@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('state_update', get_full_state(engine))

@socketio.on('start_sim')
def handle_start():
    global sim_thread
    if sim_thread is None:
        print("Starting background task...")
        sim_thread = socketio.start_background_task(simulation_loop)
        emit('status', {'msg': 'Simulation Started'})

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)
