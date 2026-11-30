export interface IPlayGame {
  PlayerEnter(): void;
  PlayerPlay(): void;
  PlayerExit(): void;
}

export enum SkillType {
  Attack,
  Treat,
  Buff,
  Debuff,
  Control,
}

export interface ISkills {
  skillList: Map<
    number,
    {
      skillName: string;
      skillDesc: string;
      skillType: SkillType;
      values: Array<number>;
    }
  >;
  useSkill(skillId: string): void;
  learnSkill(skillId: string): void;
  forgetSkill(skillId: string): void;
}
