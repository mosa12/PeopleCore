import type { Config } from "tailwindcss";
export default { content: ["./app/**/*.{js,ts,jsx,tsx}"], theme: { extend: { colors: { ink:"#172033", muted:"#718096", brand:"#4f46e5", canvas:"#f5f7fb" } } }, plugins: [] } satisfies Config;
