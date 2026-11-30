import fs from "node:fs";
import path from "node:path";
import csv from "csv-parser";
import { fileURLToPath } from "node:url";

export class CSVReader {
  public static readCSV<T>(filename: string): Promise<Array<T>> {
    return new Promise((resolve, reject) => {
      let data: Array<T> = [];
      let dir = path.dirname(fileURLToPath(import.meta.url));
      fs.createReadStream(path.resolve(dir, "../../assets", filename))
        .pipe(csv(["skillId", "skillName", "skillDesc", "skillType", "values"]))
        .on("data", (row) => {
          data.push(row as T);
        })
        .on("end", () => {
          resolve(data);
        })
        .on("error", (error) => {
          reject(error);
        });
    });
  }
}
