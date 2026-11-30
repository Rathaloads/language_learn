import { generateUUIDV4 } from "../utils/uuid.js";

export class Battle {
  private readonly _battleId: string;
  constructor() {
    this._battleId = generateUUIDV4();
  }
  public get battleId(): string {
    return this._battleId;
  }
}
