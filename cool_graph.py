from manimlib import *

class CoolGraph(Scene):
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=(-4, 4, 1),
            y_range=(-2, 2, 1),
            width=10,
            height=5,
        )

        # Define our wave functions
        wave1 = axes.get_graph(lambda x: np.sin(2 * x), color=BLUE)
        wave2 = axes.get_graph(lambda x: np.sin(3 * x), color=RED)
        combined = axes.get_graph(lambda x: np.sin(2 * x) + np.sin(3 * x), color=YELLOW)

        # Animate!
        self.play(ShowCreation(axes), run_time=1.5)
        self.wait(0.5)

        # Draw first wave
        self.play(ShowCreation(wave1, run_time=2))
        self.wait(0.5)

        # Draw second wave
        self.play(ShowCreation(wave2, run_time=2))
        self.wait(0.5)

        # Show the combined wave
        self.play(ShowCreation(combined, run_time=2))
        self.wait(1)

        # Fade out the individual waves
        self.play(
            wave1.animate.set_opacity(0.3),
            wave2.animate.set_opacity(0.3),
        )
        self.wait(1)


class SpiralGraph(Scene):
    def construct(self):
        # A mesmerizing spiral that grows
        spiral = ParametricCurve(
            lambda t: np.array([
                np.exp(0.15 * t) * np.cos(t) * 0.3,
                np.exp(0.15 * t) * np.sin(t) * 0.3,
                0
            ]),
            t_range=(0, 6 * PI),
            color=YELLOW,
            stroke_width=3,
        )

        dot = Dot(color=WHITE).scale(0.8)
        dot.move_to(spiral.get_start())

        # Draw spiral with a tracing dot
        self.play(
            ShowCreation(spiral, run_time=4),
            MoveAlongPath(dot, spiral, run_time=4),
        )
        self.play(FadeOut(dot))

        # Make the spiral rainbow colored
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        self.play(spiral.animate.set_color(colors), run_time=1.5)
        self.wait(1)

        # Rotate the whole thing
        self.play(Rotate(spiral, angle=2*PI, run_time=3, rate_func=smooth))
        self.wait(1)


class CircleToSquare(Scene):
    def construct(self):
        # Start with a circle
        circle = Circle(radius=2, color=BLUE, fill_opacity=0.5)
        square = Square(side_length=4, color=RED, fill_opacity=0.5)

        self.play(ShowCreation(circle), run_time=1)
        self.wait(0.5)

        # Transform circle to square
        self.play(Transform(circle, square), run_time=2)
        self.wait(0.5)

        # Make it spin and change color
        self.play(
            circle.animate.set_color(GREEN).rotate(PI/4),
            run_time=1.5
        )
        self.wait(1)


class FunctionTransform(Scene):
    def construct(self):
        # Create a number plane (grid)
        plane = NumberPlane(
            x_range=(-3, 3),
            y_range=(-3, 3),
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 1,
            }
        )

        # Show the plane
        self.play(ShowCreation(plane), run_time=2)
        self.wait(0.5)

        # Apply a matrix transformation (shear)
        matrix = [[1, 0.5], [0.5, 1]]
        self.play(
            plane.animate.apply_matrix(matrix),
            run_time=3
        )
        self.wait(1)

        # Apply rotation
        self.play(
            Rotate(plane, angle=PI/2, run_time=2)
        )
        self.wait(1)
