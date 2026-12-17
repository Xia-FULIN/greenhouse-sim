import { runFullSimulation } from "./climate_crop_engine.js?v=18";

self.onmessage = ({ data }) => {
  try {
    const { runs, summaries } = data ?? {};
    if (!Array.isArray(runs) || runs.some(args => !Array.isArray(args))) {
      throw new TypeError("Invalid simulation worker request");
    }
    const results = new Map();
    const response = runs.map(args => {
      const key = JSON.stringify(args);
      if (!results.has(key)) {
        const result = runFullSimulation(...args);
        results.set(key, summaries ? result.summary : result);
      }
      return results.get(key);
    });
    self.postMessage({ response });
  } catch (err) {
    self.postMessage({ error: String(err?.message ?? err) });
  }
};
