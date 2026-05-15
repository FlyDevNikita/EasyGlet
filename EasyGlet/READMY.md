<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>EasyGlet | Core Documentation</title>
    <style>
        :root {
            --primary-green: #82cc33;
            --dark-green: #2d5a27;
            --bg-black: #0a0a0a;
            --text-gray: #cbd5e1;
            --code-bg: #161b22;
        }

        body {
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            background-color: var(--bg-black);
            color: var(--text-gray);
            line-height: 1.6;
            margin: 0;
            padding: 0;
        }

        header {
            background: linear-gradient(180deg, #1a1a1a 0%, var(--bg-black) 100%);
            padding: 40px 20px;
            text-align: center;
            border-bottom: 2px solid var(--primary-green);
        }

        .logo-text {
            font-size: 3rem;
            font-weight: bold;
            letter-spacing: 2px;
            color: white;
            margin: 0;
        }

        .logo-text span { color: var(--primary-green); }

        container {
            display: block;
            max-width: 900px;
            margin: 40px auto;
            padding: 0 20px;
        }

        h2 {
            color: var(--primary-green);
            border-left: 5px solid var(--primary-green);
            padding-left: 15px;
            margin-top: 40px;
        }

        p { font-size: 1.1rem; }

        .code-box {
            background-color: var(--code-bg);
            border-radius: 8px;
            padding: 20px;
            position: relative;
            margin: 20px 0;
            border: 1px solid #30363d;
        }

        pre {
            margin: 0;
            color: #e6edf3;
            font-family: 'Consolas', 'Monaco', monospace;
            overflow-x: auto;
        }

        .comment { color: #8b949e; }
        .keyword { color: #ff7b72; }
        .function { color: #d2a8ff; }
        .string { color: #a5d6ff; }
        .number { color: #79c0ff; }

        .info-card {
            background: rgba(130, 204, 51, 0.1);
            border: 1px solid var(--primary-green);
            padding: 15px;
            border-radius: 8px;
            margin: 20px 0;
        }

        footer {
            text-align: center;
            padding: 40px;
            color: #6e7681;
            font-size: 0.9rem;
        }
    </style>
</head>
<body>

<header>
    <h1 class="logo-text">easy<span>glet</span></h1>
    <p>Simplified Game Development for Python Enthusiasts</p>
</header>

<container>
    <section>
        <h2>1. Initializing the Window</h2>
        <p>To start your project, you first need to import the <code>Window</code> class and initialize your game object. This is the heart of your application.</p>
        
        <div class="code-box">
            <pre>
<span class="keyword">from</span> Window.Window <span class="keyword">import</span> Window

<span class="comment"># Initialize the engine</span>
game = Window()</pre>
        </div>
    </section>

    <section>
        <h2>2. Creating & Resizing the Screen</h2>
        <p>Use the <code>set_screen_size</code> method to define your game's dimensions and title. To "increase" or change the size, simply modify the width and height parameters.</p>
        
        <div class="code-box">
            <pre>
<span class="comment"># set_screen_size(width, height, title)</span>
<span class="comment"># Change 800, 600 to any values (e.g., 1280, 720) to increase size</span>
game.set_screen_size(<span class="number">1280</span>, <span class="number">720</span>, <span class="string">"My Epic Game"</span>)

<span class="comment"># Finalize window creation</span>
window = game.Create_window()</pre>
        </div>
        
        <div class="info-card">
            <strong>Pro Tip:</strong> Higher resolutions like 1920x1080 will provide more workspace but may require more processing power for complex graphics.
        </div>
    </section>

    <section>
        <h2>3. Launching the Game</h2>
        <p>To run the application and start the internal game loop (processing events and drawing), call the <code>app_start()</code> method at the very end of your script.</p>
        
        <div class="code-box">
            <pre>
<span class="comment"># This starts the main loop. Nothing after this line will execute </span>
<span class="comment"># until the window is closed.</span>
game.app_start()</pre>
        </div>
    </section>

    <section>
        <h2>Full Boilerplate Example</h2>
        <div class="code-box">
            <pre>
<span class="keyword">from</span> Window.Window <span class="keyword">import</span> Window

<span class="comment"># 1. Setup</span>
game = Window()
game.set_screen_size(<span class="number">800</span>, <span class="number">600</span>, <span class="string">"EasyGlet Project"</span>)
window = game.Create_window()

<span class="comment"># 2. Events (Optional)</span>
<span class="keyword">@window.event</span>
<span class="keyword">def</span> <span class="function">on_draw</span>():
    window.clear()

<span class="comment"># 3. Run</span>
game.app_start()</pre>
        </div>
    </section>
</container>

<footer>
    Documentation for EasyGlet Framework &bull; 2026
</footer>

</body>
</html>