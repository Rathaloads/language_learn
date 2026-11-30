export class BasicUser {
  private _name: string;
  private _phone: string;
  private _email: string;
  private _balance: number = 0;

  constructor(name: string, phone: string, email: string) {
    this._name = name;
    this._phone = phone;
    this._email = email;
  }

  public get name(): string {
    return this._name;
  }

  public get phone(): string {
    return this._phone;
  }

  public get email(): string {
    return this._email;
  }

  public get balance(): number {
    return this._balance;
  }

  public toString() {
    return `User: ${this._name}, Phone: ${this._phone}, Email: ${this._email}, Balance: ${this._balance}`;
  }

  public balanceAdd(ba: number) {
    if (ba < 0) {
      throw new Error("Balance addition must be a positive number.");
    }
    this._balance += ba;
  }

  public balanceSub(ba: number) {
    if (ba < 0) {
      throw new Error("Balance subtraction must be a positive number.");
    }

    this._balance = this._balance - ba < 0 ? 0 : this._balance - ba;
  }
}
