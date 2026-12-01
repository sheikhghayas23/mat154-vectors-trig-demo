import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Vector2D:
    x: float
    y: float

    def magnitude(self) -> float:
        """Return ||v|| = sqrt(x^2 + y^2)."""
        return math.hypot(self.x, self.y)

    def direction_degrees(self) -> float:
        """Return standard-position angle in [0, 360) degrees."""
        angle = math.degrees(math.atan2(self.y, self.x))
        return angle % 360.0

    def direction_radians(self) -> float:
        """Return standard-position angle in [0, 2*pi) radians."""
        return math.radians(self.direction_degrees())

    def quadrant(self) -> str:
        """Identify quadrant or axis placement."""
        if self.x == 0 and self.y == 0:
            return "Origin (undefined angle)"
        if self.x > 0 and self.y > 0:
            return "Quadrant I"
        if self.x < 0 and self.y > 0:
            return "Quadrant II"
        if self.x < 0 and self.y < 0:
            return "Quadrant III"
        if self.x > 0 and self.y < 0:
            return "Quadrant IV"
        if self.y == 0:
            return "Positive x-axis" if self.x > 0 else "Negative x-axis"
        return "Positive y-axis" if self.y > 0 else "Negative y-axis"

    def normalize(self) -> "Vector2D":
        """Return unit vector v / ||v|| so diagonal speed doesn't exceed 1."""
        mag = self.magnitude()
        if mag == 0:
            return Vector2D(0.0, 0.0)
        return Vector2D(self.x / mag, self.y / mag)

    def scaled_to_speed(self, max_speed: float) -> "Vector2D":
        """Scale normalized direction to a target speed."""
        unit = self.normalize()
        return Vector2D(unit.x * max_speed, unit.y * max_speed)

    @staticmethod
    def from_speed_and_angle(speed: float, angle_deg: float) -> "Vector2D":
        """Convert polar speed + angle (degrees) into <x, y> components."""
        rad = math.radians(angle_deg)
        return Vector2D(speed * math.cos(rad), speed * math.sin(rad))


def diagonal_speed_bug_demo() -> None:
    """Show why pressing right (1) + up (1) gives sqrt(2) ~= 1.414 without normalization."""
    raw_diag = Vector2D(1.0, 1.0)
    fixed_diag = raw_diag.normalize()
    print("=== Diagonal Movement Speed Bug Demo ===")
    print(f"Raw diagonal input {raw_diag}: speed = {raw_diag.magnitude():.4f}x (41.4% faster!)")
    print(f"Normalized vector <{fixed_diag.x:.4f}, {fixed_diag.y:.4f}>: speed = {fixed_diag.magnitude():.4f}x\n")


def print_vector_report(label: str, vec: Vector2D) -> None:
    unit = vec.normalize()
    print(f"--- Vector {label} = <{vec.x}, {vec.y}> ---")
    print(f"  Quadrant       : {vec.quadrant()}")
    print(f"  Magnitude ||v||: {vec.magnitude():.4f}")
    print(f"  Direction Angle: {vec.direction_degrees():.2f}° ({vec.direction_radians():.4f} rad)")
    print(f"  Unit Vector    : <{unit.x:.4f}, {unit.y:.4f}> (mag = {unit.magnitude():.4f})\n")


def run_interactive_mode() -> None:
    print("=== Interactive Vector & Trig Calculator ===")
    while True:
        raw = input("Enter x,y (or press Enter to quit): ").strip()
        if not raw:
            break
        try:
            parts = [float(val.strip()) for val in raw.split(",")]
            if len(parts) != 2:
                print("Please enter two numbers separated by a comma, like: 8, 6")
                continue
            vec = Vector2D(parts[0], parts[1])
            print_vector_report("Custom", vec)

            speed_in = input("Optional target speed to scale to (or Enter to skip): ").strip()
            if speed_in:
                target_speed = float(speed_in)
                scaled = vec.scaled_to_speed(target_speed)
                reconstructed = Vector2D.from_speed_and_angle(
                    vec.magnitude(), vec.direction_degrees()
                )
                print(f"  Scaled to speed {target_speed}: <{scaled.x:.4f}, {scaled.y:.4f}>")
                print(f"  Reconstructed from mag & angle: <{reconstructed.x:.4f}, {reconstructed.y:.4f}>\n")
        except ValueError:
            print("Invalid input. Example: -9, 1")


if __name__ == "__main__":
    diagonal_speed_bug_demo()
    print_vector_report("v (Slide 4 Example)", Vector2D(8, 6))
    print_vector_report("u (Slide 5 / Project Vector)", Vector2D(6, -2))
    run_interactive_mode()