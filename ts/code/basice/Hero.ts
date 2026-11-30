import { BasicNpc } from "./BasicNpc.js";
import type { ISkills, SkillType } from "./basic.js";

export class Hero extends BasicNpc implements ISkills {
  public skillList: Map<
    number,
    {
      skillName: string;
      skillDesc: string;
      skillType: SkillType;
      values: Array<number>;
    }
  > = new Map();
  public useSkill(skillId: string): void {}
  public learnSkill(skillId: string): void {}
  public forgetSkill(skillId: string): void {}
}
