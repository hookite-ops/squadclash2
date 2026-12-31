// 모델을 받다가 연결이 끊기면 조금씩 쉬어 가며 다시 받음 (모두 다섯 번)
export function sturdy(loader) {
  const get = loader.loadAsync.bind(loader);
  loader.loadAsync = async (url, prog) => {
    for (let i = 0; ; i++) try { return await get(url, prog); } catch (e) { if (i >= 4) throw e; await new Promise((ok) => setTimeout(ok, 600 * 2 ** i)); }
  };
  return loader;
}
