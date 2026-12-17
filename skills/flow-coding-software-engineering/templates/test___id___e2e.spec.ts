import { test } from "@playwright/test";

/**
 * 本夹 keep：features/__feature_id__/test_<slug>_e2e.spec.ts
 * 无 DOM：删掉本文件。不要放到 frontend/e2e/。
 * build 时替换 fixme：创建并确认 X，刷新后实际执行 Y，断言结果。
 * 占位不算通过；提交验收前必须有本次实际执行结果。
 */
test.describe("__feature_id__", () => {
  test.fixme("看得见的 X → 刷新 → 仍能做 Y", async () => {
    throw new Error("define only: replace before verify");
  });
});
