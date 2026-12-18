
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import streamlit.components.v1 as components
import time

st.set_page_config(
    page_title="Physics Visual AI",
    page_icon="⚛️",
    layout="wide"
)


st.markdown("""
<style>

/* Негізгі фон */
.stApp {
    background: #F4F6F9;
    color: #263445;
}

/* Негізгі тақырып */
h1 {
    color: #203B59 !important;
    font-weight: 750 !important;
    letter-spacing: -0.5px;
}

/* Қосымша тақырыптар */
h2, h3 {
    color: #315B83 !important;
    font-weight: 650 !important;
}

/* Негізгі мәтін */
p, label {
    color: #435365;
}

/* Бүйірлік панель */
[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E0E6ED;
}

/* Бүйірлік панель тақырыптары */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2 {
    color: #203B59 !important;
}

/* Таңдау мәзірі */
[data-baseweb="select"] > div {
    background: #FFFFFF;
    border: 1px solid #D5DEE8;
    border-radius: 8px;
    color: #263445;
}

/* Слайдер */
.stSlider [data-baseweb="slider"] div[role="slider"] {
    background: #3978B8;
    border-color: #3978B8;
}

/* Батырмалар */
.stButton > button {
    background: #3978B8;
    color: #FFFFFF !important;
    border: 1px solid #3978B8;
    border-radius: 8px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #2E639A;
    border-color: #2E639A;
    color: #FFFFFF !important;
}

/* Көрсеткіштер */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E0E6ED;
    padding: 15px;
    border-radius: 10px;
}

/* Көрсеткіш мәндері */
[data-testid="stMetricValue"] {
    color: #315B83;
}

/* Бөлгіш сызықтар */
hr {
    border-color: #E0E6ED;
}

/* Енгізу өрістері */
[data-baseweb="input"] > div,
[data-baseweb="textarea"] {
    background: #FFFFFF;
    border-color: #D5DEE8;
    color: #263445;
}

/* Негізгі контент аралығы */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

</style>
""", unsafe_allow_html=True)

st.title("⚛️ Physics Visual AI")
st.subheader("Қазақ тіліндегі интеллектуалды физика көмекшісі")
st.write("Физикалық құбылыстарды бірге зерттейік!")

st.sidebar.title("Физика бөлімдері")
section = st.sidebar.radio(
    "Бөлімді таңдаңыз:",
    ["Механика", "Электр және магнетизм", "Атомдық физика"]
)


if section == "Механика":
    st.header("⚙️ Механика")
    model = st.selectbox(
        "Механикалық модельді таңдаңыз:",
        ["Математикалық маятник", "Серіппелі маятник", "Механикалық толқын"]
    )

    if model == "Математикалық маятник":
        st.subheader("Математикалық маятник")

        col1, col2 = st.columns(2)
        with col1:
            amplitude_deg = st.slider("Амплитуда (°)", 1, 150, 30)
            length = st.slider("Жіп ұзындығы (м)", 0.1, 3.0, 1.0)
        with col2:
            mass = st.slider("Жүк массасы (кг)", 0.1, 5.0, 1.0)
            gravity = st.slider("Еркін түсу үдеуі (м/с²)", 1.0, 20.0, 9.8)

        theta0 = np.radians(amplitude_deg)
        k = np.sin(theta0 / 2)
        phi = np.linspace(0, np.pi / 2, 500)
        integral = np.trapezoid(
            1 / np.sqrt(1 - k**2 * np.sin(phi)**2), phi
        )
        period = 4 * np.sqrt(length / gravity) * integral
        frequency = 1 / period
        omega = 2 * np.pi * frequency

        c1, c2, c3 = st.columns(3)
        c1.metric("Период", f"{period:.3f} с")
        c2.metric("Жиілік", f"{frequency:.3f} Гц")
        c3.metric("Циклдік жиілік", f"{omega:.3f} рад/с")

        
        st.markdown("### Маятник анимациясы")

        components.html(f"""
        <div style="text-align:center">
          <canvas id="pendulum" width="650" height="400"
          style="max-width:100%;border:1px solid #aaa;border-radius:12px;background:#fff">
          </canvas>
          <br>
          <button onclick="start()">▶ Бастау</button>
          <button onclick="pause()">⏸ Тоқтату</button>
          <button onclick="reset()">🔄 Қайта бастау</button>
        </div>

        <script>
        const canvas=document.getElementById("pendulum");
        const ctx=canvas.getContext("2d");

        const L={length}*100;
        const A={theta0};
        const T={period};

        let t=0;
        let running=false;
        let frame;

        function draw(){{
          ctx.clearRect(0,0,650,400);

          const x0=325;
          const y0=55;
          const angle=A*Math.cos(2*Math.PI*t/T);

          const x=x0+L*Math.sin(angle);
          const y=y0+L*Math.cos(angle);

          // Тепе-теңдік сызығы
          ctx.setLineDash([6,6]);
          ctx.strokeStyle="#999";
          ctx.beginPath();
          ctx.moveTo(x0,y0);
          ctx.lineTo(x0,Math.min(370,y0+L+25));
          ctx.stroke();
          ctx.setLineDash([]);

          // Бұрыштық ауытқу доғасы
          ctx.strokeStyle="#f59e0b";
          ctx.lineWidth=2;
          ctx.beginPath();
          ctx.arc(x0,y0,55,Math.PI/2-angle,Math.PI/2);
          ctx.stroke();

          // Тірек
          ctx.fillStyle="#444";
          ctx.fillRect(x0-35,y0-8,70,10);

          // Жіп
          ctx.strokeStyle="#333";
          ctx.lineWidth=3;
          ctx.beginPath();
          ctx.moveTo(x0,y0);
          ctx.lineTo(x,y);
          ctx.stroke();

          // Жүк
          ctx.fillStyle="#2563eb";
          ctx.beginPath();
          ctx.arc(x,y,17,0,Math.PI*2);
          ctx.fill();

          // Ұзындық белгісі
          ctx.fillStyle="#333";
          ctx.font="15px Arial";
          ctx.fillText("L = {length} м",x0+12,(y0+y)/2);

          // Ақпарат
          ctx.fillText("Уақыт: "+t.toFixed(2)+" с",20,25);
          ctx.fillText("Ауытқу: "+(angle*180/Math.PI).toFixed(1)+"°",20,48);
          ctx.fillText("Тепе-теңдік қалпы",x0+12,y0+85);
        }}

        function animate(){{
          if(!running)return;
          t+=0.025;
          draw();
          frame=requestAnimationFrame(animate);
        }}

        function start(){{
          if(!running){{
            running=true;
            animate();
          }}
        }}

        function pause(){{
          running=false;
          cancelAnimationFrame(frame);
        }}

        function reset(){{
          pause();
          t=0;
          draw();
        }}

        draw();
        </script>
        """, height=470)


        st.markdown("### Тербеліс графиктері")
        t = np.linspace(0, 3 * period, 500)
        theta = theta0 * np.cos(omega * t)
        displacement = length * theta
        velocity = -length * theta0 * omega * np.sin(omega * t)
        acceleration = -length * theta0 * omega**2 * np.cos(omega * t)

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=t, y=displacement, name="Орын ауыстыру (м)"))
        fig.add_trace(go.Scatter(x=t, y=velocity, name="Жылдамдық (м/с)"))
        fig.add_trace(go.Scatter(x=t, y=acceleration, name="Үдеу (м/с²)"))
        fig.update_layout(
            title="Маятниктің тербеліс графиктері",
            xaxis_title="Уақыт (с)",
            yaxis_title="Физикалық шама",
            hovermode="x unified"
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Энергия графиктері")
        potential = mass * gravity * length * (1 - np.cos(theta))
        kinetic = 0.5 * mass * (length * omega * theta0 * np.sin(omega * t))**2

        energy_fig = go.Figure()
        energy_fig.add_trace(go.Scatter(x=t, y=kinetic, name="Кинетикалық энергия"))
        energy_fig.add_trace(go.Scatter(x=t, y=potential, name="Потенциалдық энергия"))
        energy_fig.add_trace(go.Scatter(x=t, y=kinetic+potential, name="Толық энергия"))
        energy_fig.update_layout(
            title="Энергияның уақытқа тәуелділігі",
            xaxis_title="Уақыт (с)",
            yaxis_title="Энергия (Дж)"
        )
        st.plotly_chart(energy_fig, use_container_width=True)

        st.info("Ескерту: модельде ауа кедергісі мен тіректегі үйкеліс ескерілмейді.")

    elif model == "Серіппелі маятник":
        st.subheader("🔩 Серіппелі маятник")

        st.write(
            "Серіппеге бекітілген дененің тепе-теңдік күйінің "
            "маңындағы гармониялық тербелісін зерттеңіз."
        )

        col1, col2 = st.columns(2)

        with col1:
            mass = st.slider("Дене массасы (кг)", 0.1, 10.0, 1.0, 0.1)
            stiffness = st.slider(
                "Серіппенің қатаңдығы (Н/м)", 1, 500, 100
            )

        with col2:
            amplitude = st.slider(
                "Тербеліс амплитудасы (см)", 1, 50, 10
            )
            duration = st.slider("Зерттеу уақыты (с)", 2, 20, 8)

        A = amplitude / 100
        omega = np.sqrt(stiffness / mass)
        period = 2 * np.pi / omega
        frequency = 1 / period

        c1, c2, c3 = st.columns(3)
        c1.metric("Тербеліс периоды", f"{period:.3f} с")
        c2.metric("Жиілік", f"{frequency:.3f} Гц")
        c3.metric("Циклдік жиілік", f"{omega:.3f} рад/с")

        st.markdown("### Серіппенің қозғалыс анимациясы")

        components.html(f"""
        <div style="text-align:center">
          <canvas id="spring" width="650" height="420"
          style="max-width:100%;border:1px solid #aaa;border-radius:10px">
          </canvas>
          <br>
          <button onclick="start()">▶ Бастау</button>
          <button onclick="pause()">⏸ Тоқтату</button>
          <button onclick="reset()">🔄 Қайта бастау</button>
        </div>

        <script>
        const canvas = document.getElementById("spring");
        const ctx = canvas.getContext("2d");

        const A = {A};
        const w = {omega};
        const mass = {mass};

        let t = 0;
        let running = false;
        let frame;

        function draw() {{
            ctx.clearRect(0, 0, 650, 420);

            const equilibrium = 190;
            const y = equilibrium + A * 250 * Math.cos(w * t);

            // Тірек
            ctx.fillStyle = "#555";
            ctx.fillRect(220, 35, 210, 12);

            // Серіппе
            ctx.beginPath();
            ctx.strokeStyle = "#2563eb";
            ctx.lineWidth = 3;

            const coils = 12;
            const top = 47;
            const bottom = y;

            ctx.moveTo(325, top);

            for (let i = 1; i <= coils * 2; i++) {{
                const yy = top + (bottom - top) * i / (coils * 2 + 1);
                const xx = 325 + (i % 2 === 0 ? -22 : 22);
                ctx.lineTo(xx, yy);
            }}

            ctx.lineTo(325, bottom);
            ctx.stroke();

            // Дене
            ctx.fillStyle = "#dc7b25";
            ctx.fillRect(295, y, 60, 45);

            // Тепе-теңдік сызығы
            ctx.setLineDash([6, 5]);
            ctx.strokeStyle = "#888";
            ctx.beginPath();
            ctx.moveTo(180, equilibrium + 22);
            ctx.lineTo(470, equilibrium + 22);
            ctx.stroke();
            ctx.setLineDash([]);

            // Ақпарат
            ctx.fillStyle = "#222";
            ctx.font = "16px Arial";
            ctx.fillText("t = " + t.toFixed(2) + " с", 20, 25);
            ctx.fillText("m = " + mass + " кг", 470, 100);
            ctx.fillText("A = " + (A * 100).toFixed(0) + " см", 470, 125);
        }}

        function animate() {{
            if (!running) return;
            t += 0.025;
            draw();
            frame = requestAnimationFrame(animate);
        }}

        function start() {{
            if (!running) {{
                running = true;
                animate();
            }}
        }}

        function pause() {{
            running = false;
            cancelAnimationFrame(frame);
        }}

        function reset() {{
            pause();
            t = 0;
            draw();
        }}

        draw();
        </script>
        """, height=480)
        t = np.linspace(0, duration, 600)
        x = A * np.cos(omega * t)
        v = -A * omega * np.sin(omega * t)
        a = -A * omega**2 * np.cos(omega * t)

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=t, y=x, name="Орын ауыстыру (м)"))
        fig.add_trace(go.Scatter(x=t, y=v, name="Жылдамдық (м/с)"))
        fig.add_trace(go.Scatter(x=t, y=a, name="Үдеу (м/с²)"))
        fig.update_layout(
            title="Серіппелі маятниктің қозғалысы",
            xaxis_title="Уақыт (с)",
            yaxis_title="Физикалық шама",
            hovermode="x unified"
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Энергия графиктері")

        kinetic = 0.5 * mass * v**2
        potential = 0.5 * stiffness * x**2
        total = kinetic + potential

        energy_fig = go.Figure()
        energy_fig.add_trace(go.Scatter(x=t, y=kinetic, name="Кинетикалық энергия"))
        energy_fig.add_trace(go.Scatter(x=t, y=potential, name="Потенциалдық энергия"))
        energy_fig.add_trace(go.Scatter(x=t, y=total, name="Толық энергия"))
        energy_fig.update_layout(
            title="Энергияның уақытқа тәуелділігі",
            xaxis_title="Уақыт (с)",
            yaxis_title="Энергия (Дж)"
        )
        st.plotly_chart(energy_fig, use_container_width=True)

        st.markdown("### Физикалық формулалар")
        st.latex(r"T=2\pi\sqrt{\frac{m}{k}}")
        st.latex(r"\nu=\frac{1}{T}")
        st.latex(r"\omega=\sqrt{\frac{k}{m}}")
        st.latex(r"x=A\cos(\omega t)")
        st.latex(r"E_k=\frac{mv^2}{2}")
        st.latex(r"E_p=\frac{kx^2}{2}")

        st.info(
            "Модель идеал серіппені қарастырады. "
            "Үйкеліс пен ауа кедергісі ескерілмейді."
        )

    elif model == "Механикалық толқын":
        st.subheader("🌊 Механикалық толқын")

        st.write(
            "Толқынның таралуын, бөлшектер тербелісін "
            "және толқын параметрлерінің өзара байланысын зерттеңіз."
        )

        wave_type = st.radio(
            "Толқын түрін таңдаңыз:",
            ["Көлденең толқын", "Бойлық толқын"],
            horizontal=True
        )

        col1, col2 = st.columns(2)

        with col1:
            amplitude_cm = st.slider(
                "Амплитуда (см)", 1, 50, 10
            )
            wavelength = st.slider(
                "Толқын ұзындығы (м)", 0.5, 10.0, 4.0, 0.5
            )

        with col2:
            frequency = st.slider(
                "Жиілік (Гц)", 0.1, 5.0, 1.0, 0.1
            )
            duration = st.slider(
                "Зерттеу уақыты (с)", 2, 20, 8
            )

        A = amplitude_cm / 100
        period = 1 / frequency
        omega = 2 * np.pi * frequency
        wave_number = 2 * np.pi / wavelength
        wave_speed = wavelength * frequency

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Период", f"{period:.2f} с")
        c2.metric("Жиілік", f"{frequency:.2f} Гц")
        c3.metric("Толқын ұзындығы", f"{wavelength:.2f} м")
        c4.metric("Толқын жылдамдығы", f"{wave_speed:.2f} м/с")

        st.markdown("### Толқынның таралу анимациясы")

        components.html(f"""
        <div style="text-align:center">
        <canvas id="wave" width="700" height="320"
        style="max-width:100%;border:1px solid #aaa;border-radius:10px">
        </canvas><br>
        <button onclick="start()">▶ Бастау</button>
        <button onclick="pause()">⏸ Тоқтату</button>
        <button onclick="reset()">🔄 Қайта бастау</button>
        </div>

        <script>
        const canvas=document.getElementById("wave");
        const ctx=canvas.getContext("2d");
        const A={A};
        const lambda={wavelength};
        const f={frequency};
        const transverse={str(wave_type == "Көлденең толқын").lower()};
        let t=0,running=false,frame;

        function draw(){{
          ctx.clearRect(0,0,700,320);
          ctx.strokeStyle="#999";
          ctx.lineWidth=1;
          ctx.beginPath();
          ctx.moveTo(30,160);
          ctx.lineTo(670,160);
          ctx.stroke();

          if(transverse){{
            ctx.strokeStyle="#2563eb";
            ctx.lineWidth=3;
            ctx.beginPath();
            for(let px=0;px<=640;px++){{
              const x=px/640*4*lambda;
              const y=160-A*220*Math.sin(2*Math.PI*(x/lambda-f*t));
              if(px===0)ctx.moveTo(30+px,y);
              else ctx.lineTo(30+px,y);
            }}
            ctx.stroke();
          }} else {{
            for(let px=0;px<=640;px+=12){{
              const x=px/640*4*lambda;
              const displacement=A*100*Math.cos(
                2*Math.PI*(x/lambda-f*t)
              );
              ctx.fillStyle="#2563eb";
              ctx.beginPath();
              ctx.arc(30+px+displacement,160,4,0,Math.PI*2);
              ctx.fill();
            }}
          }}

          ctx.fillStyle="#222";
          ctx.font="16px Arial";
          ctx.fillText("Уақыт: "+t.toFixed(2)+" с",20,25);
          ctx.fillText(
            transverse?"Көлденең толқын":"Бойлық толқын",
            470,25
          );
        }}

        function animate(){{
          if(!running)return;
          t+=0.025;
          draw();
          frame=requestAnimationFrame(animate);
        }}

        function start(){{
          if(!running){{
            running=true;
            animate();
          }}
        }}

        function pause(){{
          running=false;
          cancelAnimationFrame(frame);
        }}

        function reset(){{
          pause();
          t=0;
          draw();
        }}

        draw();
        </script>
        """, height=390)

        st.markdown("### Толқынның кеңістіктік графигі")

        x = np.linspace(0, 4 * wavelength, 600)
        t_graph = st.slider(
            "Графиктегі уақыт (с)",
            0.0, float(duration), 0.0, 0.1
        )

        y = A * np.sin(
            2 * np.pi * (x / wavelength - frequency * t_graph)
        )

        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            mode="lines",
            name="Толқынның ығысуы (м)",
            line=dict(width=3)
        ))
        fig.update_layout(
            title="Механикалық толқынның кеңістіктік графигі",
            xaxis_title="Қашықтық (м)",
            yaxis_title="Ығысу (м)",
            height=450
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Бөлшектің тербеліс графигі")
        t_values = np.linspace(0, duration, 600)
        particle_x = A * np.sin(omega * t_values)

        particle_fig = go.Figure()
        particle_fig.add_trace(go.Scatter(
            x=t_values,
            y=particle_x,
            mode="lines",
            name="Бөлшек тербелісі",
            line=dict(width=4)
        ))
        particle_fig.update_layout(
            title="Бөлшек ығысуының уақытқа тәуелділігі",
            xaxis_title="Уақыт (с)",
            yaxis_title="Ығысу (м)",
            height=400
        )
        st.plotly_chart(particle_fig, use_container_width=True)

        st.markdown("### Толқынның негізгі формулалары")
        st.latex(r"v=\lambda \nu")
        st.latex(r"T=\frac{1}{\nu}")
        st.latex(r"\omega=2\pi\nu")
        st.latex(r"y(x,t)=A\sin\left(2\pi\left(\frac{x}{\lambda}-\nu t\right)\right)")

        st.write("**A** — амплитуда (м)")
        st.write("**λ** — толқын ұзындығы (м)")
        st.write("**ν** — жиілік (Гц)")
        st.write("**T** — период (с)")
        st.write("**v** — толқын жылдамдығы (м/с)")
        st.write("**ω** — циклдік жиілік (рад/с)")

        st.info(
            "Модель идеал гармониялық толқынды көрсетеді. "
            "Ортадағы энергияның таралуы қарастырылады, "
            "ал бөлшектер ортадан бірге көшіп кетпейді."
        )


elif section == "Электр және магнетизм":
    st.header("⚡ Электр және магнетизм")

    model = st.selectbox(
            "Модельді таңдаңыз:",
            ["Электр өрісі", "Магнит өрісі"]
        )

    if model == "Электр өрісі":
        st.subheader("⚡ Электр өрісінің визуализациясы")
        st.write("Екі нүктелік зарядтың электр өрісінің күш сызықтарын зерттеңіз.")

        col1, col2 = st.columns(2)

        with col1:
            q1 = st.slider("Бірінші заряд q₁ (мкКл)", -10, 10, 5)
            x1 = st.slider("Бірінші заряд орны (м)", -5.0, 0.0, -2.0, 0.5)

        with col2:
            q2 = st.slider("Екінші заряд q₂ (мкКл)", -10, 10, -5)
            x2 = st.slider("Екінші заряд орны (м)", 0.0, 5.0, 2.0, 0.5)

        st.markdown("### Электр өрісінің күш сызықтары")

        k_coulomb = 8.99e9
        q1_c = q1 * 1e-6
        q2_c = q2 * 1e-6

        fig = go.Figure()

        angles = np.linspace(0, 2*np.pi, 24)
        step_size = 0.04

        for charge_x, charge_q in [(x1, q1_c), (x2, q2_c)]:
            if charge_q == 0:
                continue

            for angle in angles:
                x = charge_x + 0.16*np.cos(angle)
                y = 0.16*np.sin(angle)

                xs = [x]
                ys = [y]

                for step in range(1200):
                    dx1 = x - x1
                    dx2 = x - x2
                    r1_sq = max(dx1**2 + y**2, 0.025)
                    r2_sq = max(dx2**2 + y**2, 0.025)

                    Ex = (
                        q1_c*dx1/r1_sq**1.5
                        + q2_c*dx2/r2_sq**1.5
                    )
                    Ey = (
                        q1_c*y/r1_sq**1.5
                        + q2_c*y/r2_sq**1.5
                    )

                    magnitude = np.hypot(Ex, Ey)

                    if magnitude < 1e-15:
                        break

                    direction = np.sign(charge_q)
                    x += direction*step_size*Ex/magnitude
                    y += direction*step_size*Ey/magnitude

                    if abs(x) > 5.2 or abs(y) > 3.2:
                        break

                    xs.append(x)
                    ys.append(y)

                    if (
                        np.hypot(x-x1, y) < 0.16
                        or np.hypot(x-x2, y) < 0.16
                    ):
                        break

                if len(xs) > 1:
                    fig.add_trace(go.Scatter(
                        x=xs,
                        y=ys,
                        mode="lines",
                        line=dict(color="orange", width=2),
                        showlegend=False
                    ))

        fig.add_trace(go.Scatter(
            x=[x1, x2],
            y=[0, 0],
            mode="markers+text",
            marker=dict(
                size=24,
                color=[
                    "red" if q1 > 0 else "blue" if q1 < 0 else "gray",
                    "red" if q2 > 0 else "blue" if q2 < 0 else "gray"
                ]
            ),
            text=[f"q₁ = {q1} мкКл", f"q₂ = {q2} мкКл"],
            textposition="top center",
            showlegend=False
        ))

        fig.update_layout(
            title="Екі нүктелік зарядтың электр өрісі",
            xaxis_title="x (м)",
            yaxis_title="y (м)",
            height=600
        )

        fig.update_xaxes(range=[-5, 5], zeroline=True)
        fig.update_yaxes(range=[-3, 3], zeroline=True, scaleanchor="x")

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Электр өрісінің кернеулігі")

        point_x = st.slider(
            "Өрісті есептеу нүктесі (м)",
            -5.0, 5.0, 0.0, 0.1
        )

        r1 = max(abs(point_x-x1), 0.05)
        r2 = max(abs(point_x-x2), 0.05)

        E1 = k_coulomb*abs(q1_c)/r1**2
        E2 = k_coulomb*abs(q2_c)/r2**2

        direction1 = np.sign(q1_c*(point_x-x1))
        direction2 = np.sign(q2_c*(point_x-x2))
        E_total = direction1*E1 + direction2*E2

        c1, c2, c3 = st.columns(3)
        c1.metric("Бірінші заряд өрісі", f"{E1:.2f} Н/Кл")
        c2.metric("Екінші заряд өрісі", f"{E2:.2f} Н/Кл")
        c3.metric("Қорытқы өріс", f"{E_total:.2f} Н/Кл")

        st.markdown("### Формулалар")
        st.latex(r"F=k\frac{|q_1q_2|}{r^2}")
        st.latex(r"E=k\frac{|q|}{r^2}")

        st.write("q — электр заряды (Кл)")
        st.write("r — арақашықтық (м)")
        st.write("E — электр өрісінің кернеулігі (Н/Кл)")
        st.write("F — электр күшінің модулі (Н)")
        st.write("k — Кулон тұрақтысы (Н·м²/Кл²)")

        st.info("Қызыл — оң заряд, көк — теріс заряд. Өріс сызықтары оң зарядтан шығады.")

    
    
    
    
    elif model == "Магнит өрісі":
        st.subheader("🧲 Тұрақты магниттің өрісі")

        st.write(
            "Жолақ магниттің айналасындағы магнит өрісінің "
            "тұйық күш сызықтарын зерттеңіз."
        )

        m = st.slider(
            "Магнит моменті (А·м²)",
            0.1, 5.0, 2.0, 0.1
        )

        st.markdown("### Магнит өрісінің күш сызықтары")

        fig = go.Figure()

        # Магниттің сыртындағы өріс сызықтары N полюсінен S полюсіне бағытталады.
        # Магниттің ішіндегі бөлігі S полюсінен N полюсіне қарай жалғасады.
        heights = np.linspace(0.48, 2.15, 9)
        x_outer = np.linspace(1.0, -1.0, 180)

        for h in heights:
            offset = 0.15 * h / heights[-1]
            y_top = offset + (h - offset) * np.sin(np.pi * (x_outer + 1.0) / 2.0)
            y_bottom = -y_top

            # Жоғарғы сыртқы доға: N -> S
            fig.add_trace(go.Scatter(
                x=x_outer,
                y=y_top,
                mode="lines",
                line=dict(color="deepskyblue", width=2),
                hoverinfo="skip",
                showlegend=False
            ))

            # Төменгі сыртқы доға: N -> S сыртқы бағытты сақтайтын жеке көрініс
            fig.add_trace(go.Scatter(
                x=x_outer,
                y=y_bottom,
                mode="lines",
                line=dict(color="deepskyblue", width=2),
                hoverinfo="skip",
                showlegend=False
            ))

            # Магнит ішіндегі жалғасы: S -> N
            fig.add_trace(go.Scatter(
                x=[-1.0, 1.0],
                y=[offset, offset],
                mode="lines",
                line=dict(color="deepskyblue", width=1.5),
                hoverinfo="skip",
                showlegend=False
            ))
            fig.add_trace(go.Scatter(
                x=[-1.0, 1.0],
                y=[-offset, -offset],
                mode="lines",
                line=dict(color="deepskyblue", width=1.5),
                hoverinfo="skip",
                showlegend=False
            ))

        # Магнит корпусы: сол жақта S, оң жақта N
        fig.add_shape(
            type="rect",
            x0=-1, y0=-0.30, x1=0, y1=0.30,
            fillcolor="royalblue",
            line=dict(color="black", width=2),
            layer="above"
        )
        fig.add_shape(
            type="rect",
            x0=0, y0=-0.30, x1=1, y1=0.30,
            fillcolor="indianred",
            line=dict(color="black", width=2),
            layer="above"
        )

        fig.add_annotation(
            x=-0.5, y=0, text="<b>S</b>",
            showarrow=False, font=dict(size=25, color="white")
        )
        fig.add_annotation(
            x=0.5, y=0, text="<b>N</b>",
            showarrow=False, font=dict(size=25, color="white")
        )

        # Сыртқы өрістің бағыты N-нен S-ке қарай көрсетіледі.
        for yy in [0.8, 1.35, -0.8, -1.35]:
            xx = 0.18
            y_at = abs(yy) * np.sin(np.pi * (xx + 1.0) / 2.0)
            y_at = y_at if yy > 0 else -y_at
            fig.add_annotation(
                x=-0.18, y=y_at,
                ax=0.18, ay=y_at,
                xref="x", yref="y", axref="x", ayref="y",
                showarrow=True, arrowhead=2,
                arrowsize=1.2, arrowwidth=1.8,
                arrowcolor="navy"
            )

        fig.update_layout(
            title="Тұрақты магниттің магнит өрісі",
            height=600,
            plot_bgcolor="white",
            margin=dict(l=40, r=40, t=70, b=40)
        )
        fig.update_xaxes(
            title="x (м)", range=[-2.5, 2.5],
            showgrid=True, gridcolor="lightgray", zeroline=True
        )
        fig.update_yaxes(
            title="y (м)", range=[-2.5, 2.5],
            showgrid=True, gridcolor="lightgray",
            scaleanchor="x", scaleratio=1, zeroline=True
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Магнит индукциясын есептеу")

        col1, col2 = st.columns(2)
        with col1:
            x_point = st.slider(
                "Нүктенің x координатасы (м)",
                -3.0, 3.0, 2.0, 0.1
            )
        with col2:
            y_point = st.slider(
                "Нүктенің y координатасы (м)",
                -3.0, 3.0, 1.0, 0.1
            )

        # Магнит моменті x осі бойымен бағытталған идеал диполь өрісі.
        r2 = x_point**2 + y_point**2
        r = np.sqrt(max(r2, 1e-12))
        r3 = r**3
        r5 = r**5

        Bx = 1e-7 * m * (3 * x_point**2 / r5 - 1 / r3)
        By = 1e-7 * m * (3 * x_point * y_point / r5)
        B = np.hypot(Bx, By)

        st.markdown("### Нәтижелер")
        st.write(f"**Bx = {Bx:.3e} Тл**")
        st.write(f"**By = {By:.3e} Тл**")
        st.write(f"**Магнит индукциясы B = {B:.3e} Тл**")

        st.markdown("### Магнит өрісінің формуласы")
        st.latex(
            r"\vec B = \frac{\mu_0}{4\pi r^3}"
            r"\left[3(\vec m\cdot\hat r)\hat r-\vec m\right]"
        )

        st.write("**B** — магнит индукциясы (Тл)")
        st.write("**m** — магнит моменті (А·м²)")
        st.write("**r** — магнит центрінен нүктеге дейінгі қашықтық (м)")
        st.write("**μ₀** — магнит тұрақтысы (Н/А²)")
elif section == "Атомдық физика":
    st.header("⚛️ Атомдық физика")

    model = st.selectbox(
        "Атомдық физика моделін таңдаңыз:",
        ["Атом құрылысы", "Бор атомының моделі", "Фотоэффект"]
    )
    if model == "Атом құрылысы":
        st.subheader("⚛️ Атом құрылысының моделі")

        col1, col2 = st.columns(2)
        with col1:
            protons = st.slider("Протон саны", 1, 10, 3, key="atom_p")
        with col2:
            neutrons = st.slider("Нейтрон саны", 0, 12, 4, key="atom_n")

        elements = {
            1: ("Сутек", "H"), 2: ("Гелий", "He"),
            3: ("Литий", "Li"), 4: ("Бериллий", "Be"),
            5: ("Бор", "B"), 6: ("Көміртек", "C"),
            7: ("Азот", "N"), 8: ("Оттек", "O"),
            9: ("Фтор", "F"), 10: ("Неон", "Ne")
        }

        element_name, symbol = elements[protons]
        st.write(f"### {element_name} ({symbol})")

        import numpy as np
        import plotly.graph_objects as go

        fig = go.Figure()
        theta = np.linspace(0, 2*np.pi, 200)

        # Электрондық қабаттар
        for radius in [1.5, 2.7]:
            fig.add_trace(go.Scatter(
                x=radius*np.cos(theta),
                y=radius*np.sin(theta),
                mode="lines",
                line=dict(color="lightblue", dash="dash", width=2),
                showlegend=False
            ))

        # Ядро бөлшектерінің орналасуы
        rng = np.random.default_rng(10)
        count = protons + neutrons
        angles = rng.uniform(0, 2*np.pi, count)
        radii = 0.35*np.sqrt(rng.uniform(0, 1, count))

        nx = radii*np.cos(angles)
        ny = radii*np.sin(angles)

        # Ядроның шекарасы
        fig.add_shape(
            type="circle",
            x0=-0.55, y0=-0.55,
            x1=0.55, y1=0.55,
            line=dict(color="black", width=2),
            fillcolor="rgba(180,180,180,0.15)"
        )

        fig.add_trace(go.Scatter(
            x=nx[:protons],
            y=ny[:protons],
            mode="markers",
            marker=dict(size=18, color="red"),
            name="Протон"
        ))

        fig.add_trace(go.Scatter(
            x=nx[protons:],
            y=ny[protons:],
            mode="markers",
            marker=dict(size=18, color="gray"),
            name="Нейтрон"
        ))

        # Электрондардың бастапқы координаттары
        def get_electrons(shift):
            ex, ey = [], []

            for i in range(protons):
                if i < 2:
                    radius = 1.5
                    shell_count = min(protons, 2)
                    index = i
                else:
                    radius = 2.7
                    shell_count = protons - 2
                    index = i - 2

                angle = 2*np.pi*index/shell_count + shift
                ex.append(radius*np.cos(angle))
                ey.append(radius*np.sin(angle))

            return ex, ey

        ex, ey = get_electrons(0)

        # Электрондар
        fig.add_trace(go.Scatter(
            x=ex, y=ey,
            mode="markers",
            marker=dict(size=15, color="blue"),
            name="Электрон"
        ))

        # Анимация кадрлары
        frames = []

        for i in range(60):
            ex, ey = get_electrons(2*np.pi*i/60)

            frames.append(go.Frame(
                data=[go.Scatter(x=ex, y=ey)],
                traces=[4],
                name=str(i)
            ))

        fig.frames = frames

        fig.update_layout(
            title="Атом құрылысының моделі",
            height=520,
            xaxis=dict(visible=False, range=[-3.2, 3.2]),
            yaxis=dict(
                visible=False,
                range=[-3.2, 3.2],
                scaleanchor="x"
            ),
            updatemenus=[dict(
                type="buttons",
                showactive=False,
                buttons=[
                    dict(
                        label="▶ Бастау",
                        method="animate",
                        args=[None, {
                            "frame": {"duration": 80, "redraw": True},
                            "fromcurrent": True,
                            "transition": {"duration": 0}
                        }]
                    ),
                    dict(
                        label="⏸ Тоқтату",
                        method="animate",
                        args=[[None], {
                            "mode": "immediate",
                            "frame": {"duration": 0, "redraw": False},
                            "transition": {"duration": 0}
                        }]
                    )
                ]
            )],
            margin=dict(l=20, r=20, t=50, b=50)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.write(f"**Протон саны:** {protons}")
        st.write(f"**Нейтрон саны:** {neutrons}")
        st.write(f"**Электрон саны:** {protons}")
        st.write(f"**Массалық сан:** {protons + neutrons}")

        st.caption(
            "Модель атом құрылысын шартты түрде көрсетеді. "
            "Электрондардың нақты күйі классикалық орбита емес."
        )

    elif model == "Бор атомының моделі":
        st.subheader("⚛️ Бор атомының анимациялық моделі")

        col1, col2 = st.columns(2)
        with col1:
            protons = st.slider("Протон саны", 1, 10, 3, key="bohr_p")
        with col2:
            neutrons = st.slider("Нейтрон саны", 0, 12, 4, key="bohr_n")

        elements = {
            1: ("Сутек", "H"), 2: ("Гелий", "He"),
            3: ("Литий", "Li"), 4: ("Бериллий", "Be"),
            5: ("Бор", "B"), 6: ("Көміртек", "C"),
            7: ("Азот", "N"), 8: ("Оттек", "O"),
            9: ("Фтор", "F"), 10: ("Неон", "Ne")
        }

        name, symbol = elements[protons]
        st.write(f"### {name} ({symbol})")

        import numpy as np
        import plotly.graph_objects as go

        fig = go.Figure()
        theta = np.linspace(0, 2*np.pi, 200)

        # Энергетикалық қабаттар
        for radius, shell_name in [
            (1.5, "K қабаты"),
            (2.7, "L қабаты")
        ]:
            fig.add_trace(go.Scatter(
                x=radius*np.cos(theta),
                y=radius*np.sin(theta),
                mode="lines",
                line=dict(color="lightblue", dash="dash", width=2),
                name=shell_name
            ))

        # Ядро
        rng = np.random.default_rng(10)
        count = protons + neutrons
        angles = rng.uniform(0, 2*np.pi, count)
        radii = 0.35*np.sqrt(rng.uniform(0, 1, count))

        fig.add_shape(
            type="circle",
            x0=-0.55, y0=-0.55,
            x1=0.55, y1=0.55,
            line=dict(color="black", width=2),
            fillcolor="rgba(180,180,180,0.15)"
        )

        fig.add_trace(go.Scatter(
            x=radii[:protons]*np.cos(angles[:protons]),
            y=radii[:protons]*np.sin(angles[:protons]),
            mode="markers",
            marker=dict(size=18, color="red"),
            name="Протон"
        ))

        fig.add_trace(go.Scatter(
            x=radii[protons:]*np.cos(angles[protons:]),
            y=radii[protons:]*np.sin(angles[protons:]),
            mode="markers",
            marker=dict(size=18, color="gray"),
            name="Нейтрон"
        ))

        # Электрондардың координаттары
        def get_bohr_electrons(shift):
            ex, ey = [], []

            for i in range(protons):
                if i < 2:
                    radius = 1.5
                    shell_count = min(protons, 2)
                    index = i
                else:
                    radius = 2.7
                    shell_count = protons - 2
                    index = i - 2

                angle = 2*np.pi*index/shell_count + shift
                ex.append(radius*np.cos(angle))
                ey.append(radius*np.sin(angle))

            return ex, ey

        ex, ey = get_bohr_electrons(0)

        fig.add_trace(go.Scatter(
            x=ex, y=ey,
            mode="markers",
            marker=dict(size=15, color="blue"),
            name="Электрон"
        ))

        # Электрон қозғалысының кадрлары
        frames = []

        for i in range(60):
            ex, ey = get_bohr_electrons(2*np.pi*i/60)

            frames.append(go.Frame(
                data=[go.Scatter(x=ex, y=ey)],
                traces=[4],
                name=str(i)
            ))

        fig.frames = frames

        fig.update_layout(
            title="Бор атомының моделі",
            height=520,
            xaxis=dict(visible=False, range=[-3.2, 3.2]),
            yaxis=dict(
                visible=False,
                range=[-3.2, 3.2],
                scaleanchor="x"
            ),
            updatemenus=[dict(
                type="buttons",
                showactive=False,
                buttons=[
                    dict(
                        label="▶ Бастау",
                        method="animate",
                        args=[None, {
                            "frame": {"duration": 80, "redraw": True},
                            "fromcurrent": True,
                            "transition": {"duration": 0}
                        }]
                    ),
                    dict(
                        label="⏸ Тоқтату",
                        method="animate",
                        args=[[None], {
                            "mode": "immediate",
                            "frame": {"duration": 0, "redraw": False},
                            "transition": {"duration": 0}
                        }]
                    )
                ]
            )],
            margin=dict(l=20, r=20, t=50, b=50)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.write(f"**Протон саны:** {protons}")
        st.write(f"**Нейтрон саны:** {neutrons}")
        st.write(f"**Электрон саны:** {protons}")
        st.write(
            f"**Электрондық конфигурация:** "
            f"{min(protons, 2)}, {max(0, protons-2)}"
        )

        st.info(
            "K қабатында ең көбі 2 электрон, "
            "L қабатында ең көбі 8 электрон орналасады. "
            "Бұл — Бор моделінің шартты көрінісі."
        )


    elif model == "Фотоэффект":
            st.subheader("☀️ Фотоэффект құбылысы")

            frequency = st.slider(
                "Жарық жиілігі (10¹⁴ Гц)",
                1.0, 12.0, 6.0, 0.5
            )

            work_function = st.select_slider(
                "Металлдың шығу жұмысы (эВ)",
                options=[1.0, 2.0, 3.0, 4.0, 5.0],
                value=2.0
            )

            h = 4.136e-15
            photon_energy = h * frequency * 1e14
            kinetic_energy = photon_energy - work_function

            import numpy as np
            import plotly.graph_objects as go

            fig = go.Figure()

            # Металл пластина
            fig.add_shape(
                type="rect",
                x0=-3, y0=-1.5, x1=0, y1=1.5,
                fillcolor="lightgray",
                line=dict(color="gray", width=2)
            )

            # Жарық фотондары
            for i in range(5):
                y = -1 + i * 0.5

                fig.add_annotation(
                    x=-0.1, y=y,
                    ax=-2.8, ay=y,
                    xref="x", yref="y",
                    axref="x", ayref="y",
                    text="",
                    showarrow=True,
                    arrowhead=3,
                    arrowcolor="orange",
                    arrowsize=1.5,
                    arrowwidth=3
                )

            # Электрондардың бөлінуі
            if kinetic_energy > 0:
                for i in range(5):
                    y = -1 + i * 0.5

                    fig.add_trace(go.Scatter(
                        x=[0.4, 0.9, 1.5],
                        y=[y, y + 0.1, y + 0.2],
                        mode="lines+markers",
                        line=dict(color="blue", width=2),
                        marker=dict(size=8),
                        showlegend=(i == 0),
                        name="Электрон"
                    ))

            fig.update_layout(
                title="Фотоэффекттің шартты көрінісі",
                height=450,
                xaxis=dict(visible=False, range=[-3.5, 2]),
                yaxis=dict(visible=False, range=[-2, 2])
            )

            st.plotly_chart(fig, use_container_width=True)

            st.write(f"**Фотон энергиясы:** {photon_energy:.2f} эВ")
            st.write(f"**Металлдың шығу жұмысы:** {work_function:.2f} эВ")

            if kinetic_energy > 0:
                st.success(
                    f"Фотоэффект байқалады. "
                    f"Электронның максимал кинетикалық энергиясы: "
                    f"{kinetic_energy:.2f} эВ"
                )
            else:
                st.warning(
                    "Фотоэффект байқалмайды. "
                    "Фотон энергиясы металлдың шығу жұмысынан аз."
                )

            st.info(
                "Эйнштейн теңдеуі: hν = Aшығу + Eкин. "
                "Фотоэффект фотон энергиясы металлдың шығу "
                "жұмысынан кем болмаған жағдайда жүреді."
            )
