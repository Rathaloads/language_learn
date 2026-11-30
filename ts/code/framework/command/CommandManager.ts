import type { ICommand } from "./types.js";

export class CommandManager {
  private static _instance: CommandManager;
  public static get Instance(): CommandManager {
    return this._instance;
  }
  public static Initialize() {
    this._instance = new CommandManager();
  }

  public execute(command: ICommand): void {}
}
