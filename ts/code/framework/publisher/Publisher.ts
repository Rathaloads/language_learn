import type { Listener } from "./Listener.js";

export class Publisher {
  private _listeners: Map<string, Listener[]> = new Map();

  private static _instance: Publisher;

  public static Initialize() {
    this._instance = new Publisher();
  }

  public static get Instance(): Publisher {
    return this._instance;
  }

  // 订阅
  public subscribe(event: string, listener: Listener): void {
    if (!this._listeners.has(event)) {
      this._listeners.set(event, []);
    }
    this._listeners.get(event)?.push(listener);
    console.log(`Publisher: subscribe ${event}:__`, listener.toString());
  }
  // 注销
  public unsubscribe(event: string, listener: Listener): void {
    if (!this._listeners.has(event)) {
      return;
    }
    this._listeners
      .get(event)
      ?.splice(this._listeners.get(event)?.indexOf(listener) ?? -1, 1);
    console.log(`Publisher: unsubscribe ${event}:__`, listener.toString());
  }
  // 发布
  public publish<T>(event: string, data: T): void {
    if (!this._listeners.has(event)) {
      return;
    }
    this._listeners.get(event)?.forEach((listener) => listener.invoke(data));
  }
}
