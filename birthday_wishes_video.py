
from manim import *

class Birthday(Scene):
    def construct(self):

        self.camera.background_color = "#100B2B"

        # 1. Welcome Title

        title = Text(
            "Let's Celebrate!",
            color=BLUE,
            font_size=75,
            weight=BOLD
        )

        self.play(
            FadeIn(title, scale=0.7),
            run_time=1.5
        )

        self.play(
            title.animate.to_edge(UP),
            run_time=1
        )

        # 2. Countdown Animation

        for i in range(3, 0, -1):

            number = Text(
                str(i),
                font_size=120,
                color=YELLOW,
                weight=BOLD
            )

            self.play(
                GrowFromCenter(number),
                run_time=0.7
            )

            self.play(
                number.animate.scale(1.5),
                run_time=0.3
            )

            self.play(
                FadeOut(number),
                run_time=0.4
            )

        # 3. Birthday Wish

        wish = Text(
            "HAPPY BIRTHDAY!!\n     DEAR FRIEND",
            color=PINK,
            font_size=65,
            weight=BOLD
        )

        self.play(
            Write(wish),
            run_time=2
        )

        self.wait(1)

        self.play(
            FadeOut(wish)
        )

        # 4. Birthday Cake Using Shapes

        cake_base = RoundedRectangle(
            width=2.5,
            height=1,
            corner_radius=0.15,
            color=PINK,
            fill_color=PINK,
            fill_opacity=1
        )

        cake_base.move_to(DOWN * 1.5)

        cake_top = RoundedRectangle(
            width=2.1,
            height=0.5,
            corner_radius=0.1,
            color=YELLOW,
            fill_color=YELLOW,
            fill_opacity=1
        )

        cake_top.next_to(cake_base, UP, buff=0)

        candle = Rectangle(
            width=0.15,
            height=0.7,
            color=BLUE,
            fill_color=BLUE,
            fill_opacity=1
        )

        candle.next_to(cake_top, UP, buff=0)

        flame = Dot(
            color=ORANGE,
            radius=0.12
        )

        flame.next_to(candle, UP, buff=0)

        cake = VGroup(
            cake_base,
            cake_top,
            candle,
            flame
        )

        self.play(
            FadeIn(cake, shift=UP),
            run_time=1.5
        )

        self.play(
            Indicate(flame, color=YELLOW),
            run_time=1
        )

        self.wait(1)

        # 5. Final Birthday Message

        final_text = Text(
            "May All Your Dreams Come True!",
            color=YELLOW,
            font_size=35
        )

        final_text.move_to(UP * 2)

        self.play(
            Write(final_text),
            run_time=2
        )

        self.wait(2)

        # 6. Python Developer Credit

        credit = Text(
            "Created By - Anjali Maurya\n       (Python Developer)",
            color=PINK,
            font_size=40
        )

        self.play(
            FadeOut(final_text),
            FadeOut(cake),
            FadeOut(title)
        )

        self.play(
            FadeIn(credit, scale=0.8),
            run_time=1.5
        )

        self.wait(2)

        self.play(
            FadeOut(credit)
        )
