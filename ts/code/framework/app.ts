export class App {
  private static _instance: App;
  public static get Instance(): App {
    return this._instance;
  }
  public static Initialize() {
    this._instance = new App();
  }
}
