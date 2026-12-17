import { runFullSimulation } from "./climate_crop_engine.js?v=16";

self.onmessage = ({ data: { runs, summaries } }) => {
  try {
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
    self.postMessage({ error: String(err.message || err) });
  }
};
