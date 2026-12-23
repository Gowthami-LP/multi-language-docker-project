export default function App() {
  return (
    <main className="page">
      <section className="card">
        <p className="eyebrow">MULTI-LANGUAGE DOCKER PROJECT</p>
        <h1>Hello from React!</h1>
        <p>This React application was built in a Node.js stage and is served by Nginx.</p>
        <div className="status"><span /> React container is running</div>
        <ul>
          <li>Build tool: Vite</li>
          <li>Production web server: Nginx</li>
          <li>Container port: 80</li>
        </ul>
      </section>
    </main>
  );
}
