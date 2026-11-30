export class Listener {
  public callback: Function;
  public scope?: any;

  constructor(callback: Function, scope?: any) {
    this.callback = callback;
    this.scope = scope;
  }

  public invoke(eventData: any): void {
    this.callback.call(this.scope ?? globalThis, eventData);
  }

  public toString(): string {
    return `Listener: ${this.callback.toString()}, Scope: ${this.scope?.toString()}`;
  }
}
