from rlbot.agents.base_agent import BaseAgent, SimpleControllerState
from rlbot.utils.structures.game_data_struct import GameTickPacket
from rlbot.utils.structures.ball_prediction_struct import BallPrediction
from rlbot.utils.game_state_util import BallState, CarState, GameState, Physics, Vector3, Rotator
import math

class MetaBot(BaseAgent):
    def initialize_agent(self):
        self.controller_state = SimpleControllerState()

    def get_output(self, packet: GameTickPacket) -> SimpleControllerState:
        my_car = packet.game_cars[self.index]
        ball = packet.game_ball
        
        # Ir hacia la pelota
        car_location = my_car.physics.location
        ball_location = ball.physics.location
        
        car_to_ball = ball_location - car_location
        car_yaw = my_car.physics.rotation.yaw
        
        # Angulo hacia la pelota
        ball_angle = math.atan2(car_to_ball.y, car_to_ball.x)
        angle_diff = ball_angle - car_yaw
        
        # Normalizar angulo
        if angle_diff > math.pi:
            angle_diff -= 2 * math.pi
        if angle_diff < -math.pi:
            angle_diff += 2 * math.pi
            
        # Girar hacia la pelota
        self.controller_state.steer = angle_diff * 2.5
        self.controller_state.throttle = 1.0
        self.controller_state.boost = abs(angle_diff) < 0.3
        
        return self.controller_state