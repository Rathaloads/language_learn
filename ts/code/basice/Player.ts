import { BasicUser } from './BasicUser.js';
import type { IPlayGame } from './basic.js';

export class Player extends BasicUser implements IPlayGame {
    private _score: number = 0;
    private _level: number = 0;
    private _playerId: string = "";

    constructor(name: string, phone: string, email: string) {
        super(name, phone, email);
        this._initPlayerData();
    }

    private _initPlayerData() {
        this._score = 0;
        this._level = 0;
        this._playerId = this.generatePlayerId();
    }

    private generatePlayerId(): string {
        const timestamp = Date.now().toString(36);
        const randomPart = Math.random().toString(36).substring(2, 8);
        let str = `${timestamp}${randomPart}`;
        // 返回随机打乱的字符串数组
        return str.split('').sort(() => Math.random() - 0.5).join('');
    }

    public get score(): number {
        return this._score;
    }

    public get level(): number {
        return this._level;
    }

    public get playerId(): string {
        return this._playerId;
    }

    public scoreAdd(points: number) {
        if (points < 0) {
            throw new Error('Score addition must be a positive number.');
        }
        this._score += points;
    }

    public scoreSub(points: number) {
        if (points < 0) {
            throw new Error('Score subtraction must be a positive number.');
        }
        this._score = this._score - points < 0 ? 0 : this._score - points;
    }

    public levelUp() {
        this._level += 1;
    }

    public override toString() {
        return `Player: ${this.name}, Phone: ${this.phone}, Email: ${this.email}, Balance: ${this.balance}, Score: ${this._score}, Level: ${this._level}, Player ID: ${this._playerId}`;
    }

    public PlayerEnter(): void {
        console.log(`${this.name} has entered the game.`);
    }

    public PlayerPlay(): void {
        console.log(`${this.name} is playing the game.`);
    }

    public PlayerExit(): void {
        console.log(`${this.name} has exited the game.`);
    }
}