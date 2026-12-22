import { Config } from "@remotion/cli/config";
if (process.env.WALT_BROWSER) Config.setBrowserExecutable(process.env.WALT_BROWSER); Config.setChromiumOpenGlRenderer("angle"); Config.setConcurrency(1); Config.setDelayRenderTimeoutInMilliseconds(240000);
