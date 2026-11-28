import { resolve } from "path";
import { defineConfig } from "vite";
import data from "./data.json" with { type: "json" };

export default defineConfig({
  plugins: [
    {
      name: "pluto-year-count",
      transformIndexHtml: (html) =>
        html.replaceAll("%PLUTO_YEAR_COUNT%", Object.keys(data).length),
    },
  ],
  build: {
    rollupOptions: {
      input: {
        main: resolve(import.meta.dirname, "index.html"),
        src: resolve(import.meta.dirname, "src/about.html"),
      },
    },
  },
});
