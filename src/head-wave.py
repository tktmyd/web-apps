import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    return mo, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Head Waves
    """)
    return


@app.cell
def _(np, plt):
    def draw_wavefront(t, v1=5.0, v2=7.0, h=30.0,
                       direct=True, reflected=True,
                       transmitted=True, head=True,
                       wavelets=True):

        fig, ax = plt.subplots(figsize=(10, 4))

        xmax = 240
        zmax = 60

        # 構造
        ax.axhspan(0, h, color="#f8f5e8")
        ax.axhspan(h, zmax, color="#e3e8ed")
        ax.axhline(h, color="0.3", lw=1)

        ax.plot(0, 0, "*", ms=12, color="black",
                clip_on=False, zorder=10)

        ax.text(xmax-3, h-2, f"{v1:.1f} km/s", ha="right")
        ax.text(xmax-3, h+6, f"{v2:.1f} km/s", ha="right")

        # 直接波・反射波
        theta = np.linspace(0, np.pi/2, 1001)

        x = v1*t*np.sin(theta)
        z = v1*t*np.cos(theta)

        if direct:
            mask = z <= h
            ax.plot(x[mask], z[mask], color="C0", lw=2)

        if reflected:
            zr = 2*h - z
            mask = (zr >= 0) & (zr <= h)
            ax.plot(x[mask], zr[mask], color="C2", lw=2)

        # 臨界角
        ic = np.arcsin(v1/v2)
        xc = h*np.tan(ic)
        tc = h/(v1*np.cos(ic))

        # 透過波
        if transmitted:
            i = np.linspace(0, ic, 1001)
            j = np.arcsin(np.clip(v2/v1*np.sin(i), 0, 1))

            tb = h/(v1*np.cos(i))

            x = h*np.tan(i) + v2*(t-tb)*np.sin(j)
            z = h + v2*(t-tb)*np.cos(j)

            mask = t >= tb
            ax.plot(x[mask], z[mask], color="C0", lw=2)

        # Head wave
        if t >= tc:

            xf = xc + v2*(t-tc)

            # 境界面上の素元波
            if wavelets:
                theta = np.linspace(0, np.pi, 301)

                for xi in np.arange(xc, xf, 5.0):

                    r = v1/v2*(xf-xi)

                    x = xi + r*np.cos(theta)
                    z = h - r*np.sin(theta)

                    ax.plot(x, z, color="C3", lw=1.5,
                            alpha=0.2)

                    ax.plot(xi, h, ".", color="C3", ms=4, alpha=0.5)


            # 素元波の包絡線
            if head:
                xi = np.array([xc, xf])
                r = v1/v2*(xf-xi)

                x = xi + r*np.sin(ic)
                z = h - r*np.cos(ic)

                ax.plot(x, z, color="C3", lw=2.5, alpha=0.5)
                ax.plot(xf, h, "o", color="C3", ms=7)

        ax.set_xlim(0, xmax)
        ax.set_ylim(zmax, 0)
        ax.set_aspect("equal")

        ax.set_xlabel("Distance [km]")
        ax.set_ylabel("Depth [km]")
        ax.set_title(f"t = {t:.1f} s", loc="right")

        return fig

    return (draw_wavefront,)


@app.cell
def _(mo, np):
    sl_time = mo.ui.slider(value=0, steps=np.arange(0, 500, 2)/10, show_value=True)
    cb_direct = mo.ui.checkbox(value=True)
    cb_reflect = mo.ui.checkbox(value=True)
    cb_transmitted = mo.ui.checkbox(value=True)
    cb_head = mo.ui.checkbox(value=True)
    cb_wavelets = mo.ui.checkbox(value=True)
    return cb_direct, cb_head, cb_reflect, cb_transmitted, cb_wavelets, sl_time


@app.cell
def _(
    cb_direct,
    cb_head,
    cb_reflect,
    cb_transmitted,
    cb_wavelets,
    draw_wavefront,
    sl_time,
):
    draw_wavefront(sl_time.value, direct=cb_direct.value, reflected=cb_reflect.value, 
                   transmitted = cb_transmitted.value, 
                  head=cb_head.value, wavelets=cb_wavelets.value)
    return


@app.cell(hide_code=True)
def _(mo, sl_time):
    mo.md(rf"""
    time [s] :   {sl_time}
    """)
    return


@app.cell(hide_code=True)
def _(cb_direct, cb_head, cb_reflect, cb_transmitted, cb_wavelets, mo):
    mo.md(rf"""
    | 種類 | On/Off | 
    | :--- | :---: | 
    |直達波  |  {cb_direct}  | 
    | 反射波 | {cb_reflect}  | 
    | 屈折波 | {cb_transmitted} |
    | 素元波 |{cb_wavelets} |
    |  ヘッドウェーブ | {cb_head}  |
    """)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
