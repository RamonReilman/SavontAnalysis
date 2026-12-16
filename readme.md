# savont-analyser: Savont-support tool
## Description
This repository contains a Python 3 command-line tool that is used and created for my Savont pipeline internship project. It was used to generate different analyses, databases, and results.

### Tool features
- Different Analysis options
- Generation of custom reference databases
- Implementation of the Savont tie-breaking system.

## Table of Contents
- [Installation](#installation)
- [Running the tool](#running-the-tool)
  - [Analysis modules](#Analyses-submodules)
    - [basic_overview](#basic_overview)
    - [profile2CAMI](#profile2cami)
    - [assignment_overview](#assignment_overview)
    - [richness_overview](#richness_overview)
    - [loss_overview](#loss_overview)
  - [Database modules](#Database-submodules)
    - [customdb](#customdb)
    - [mergeDB](#mergedb)
    - [PR2Transform](#pr2transform)
    - [savont_result_merger](#savont_result_merger)

## System requirements and Installation

*Operating system*:
- Linux

*Main versions*:
- Python 3.13.15

### Installation
```bash
git clone https://github.com/RamonReilman/SavontAnalysis.git
cd SavontAnalysis
pip install -e .
```

After installation, you can run the application using the following command:
```bash
savont-analyse -h
```

## Running the tool
Since the tool uses multiple types of modules and tools, 
the following section provides an overview of every submodule in the tool. 
This includes the input data, parameters, and output.

### Analyses submodules
The output of each submodule can be found in the `docs/outputs/` directory. 
The directories here are named after the submodule used to generate the outputs.
#### basic_overview
Gives a basic overview of Savont results, including a barchart and sunburst plot. 

*Preview commandline*:
```bash
savont-analyse basic_overview [-h] --input_dir INPUT_DIR [--output_dir OUTPUT_DIR] [--top TOP] [--taxonomic_rank {species,genus}] [--db {silva,greengenes}]
```

*Input data*:
- Savont classify directory

*output*:

The first plot that gets generated is the abundance_plot.
![Abundance plot image](docs/outputs/basic_overview/abundance_plot.png)

for all samples in `species_abundance`, this plot shows the `--top` most abundant classifications at the specified `--taxonomic rank`.

The second plot that gets generated is a sunburst plot, in HTML. The following image is a large screenshot of this plot
![Sunburst plot highlight](docs/outputs/basic_overview/sunburst_image.png)

*Command line arguments*:
##### Mandatory
- `--input_dir`: Savont classify directory
##### Optional
- `--output_dir`: Directory where plots should be written to. (Default = `./`)
- `--top`: Filter data to use the top X amount of species (Default = 0)
- `--taxonomic_rank`: The taxonomic rank to use for the abundance chart (`species` or `genus`. Default = `species`)
- `--db`: the database used (either `silva` or `greengenes`, default = `silva`)

#### profile2CAMI
Converts any WF-16s or Savont abundance output into the CAMI2 file format. This format is supported by OPAL (A tool to evaluate and compare different results). It generates its **own** IDs for the taxonomic ranks in the input data.

*Preview commandline*:
```bash
savont-analyse profile2CAMI [-h] --input_dir INPUT_DIR [--output_dir OUTPUT_DIR] --tool {savont,wf-16s,nanosim} --sampleID SAMPLEID
```

*Input data*:
- Savont classify directory

*output*:
The Savont species abundance file, transformed into the CAMI2 format.

*Command line arguments*:
#### Mandatory
- `--input_dir`: Savont classify directory
- `--tool`: the tool used to generate the input (`savont`, `wf-16s`, `nanosim`)
- `--sampleID`: name of sampleID in the header. This should be the same for all files during an opal run.

#### Optional
- `--output_dir`: Directory where the plots should be written to (Default = `./`)


#### assignment_overview
This submodule provides an overview of the assignment rates in the Savont classify output

*Preview commandline*:
```bash
savont-analyse assignment_overview [-h] --input_dir INPUT_DIR [--output OUTPUT]                                     (SavontAnalysis) 
```

*Input data*:
- Savont classify directory

*output*:

A table containing an `assignment %`, `informative %`, and `environmental %` value. These values are calculated for all taxonomic ranks in the file.
- Assignment %: The percentage of taxonomic rank values that are **not** equal to "UNCLASSIFIED" or "UNKNOWN"
- Informative %: The percentage of taxonomic rank values that do not contain "unclassified" "unknown" "incertae[ _]sedis" or "X-" in their name.
- Environmental %: The percentage of taxonomic rank values that contain "uncultured", "metagenome", "marine"

| rank         | assignment % | informative % | environmental %     |
|--------------|--------------|---------------|---------------------|
| Species      | 24.2         | 24.1          | 0.20000000000000284 |
| Genus        | 63.7         | 61.2          | 0.20000000000000284 |
| Family       | 95.6         | 95.5          | 0.0                 |
| Order        | 97.6         | 11.2          | 0.0                 |
| Class        | 98.4         | 98.4          | 0.0                 |
| Phylum       | 98.5         | 98.5          | 0.0                 |
| clade        | 0.0          | 0.0           | 0.0                 |
| superkingdom | 98.5         | 98.5          | 0.0                 |

*Command line arguments*:
##### Mandatory
- `--input_dir`: Savont classify directory

##### Optional
- `--output`: Name and directory of the tsv file written as output. (Default = `./assignment.tsv`)

### richness_overview
This submodule provides an overview of the richness of the dataset.

*Preview commandline*:
```bash
savont-analyse richness_overview [-h] --input_dir INPUT_DIR [--thresholds THRESHOLDS [THRESHOLDS ...]] [--max_abundance MAX_ABUNDANCE] [--min_reads MIN_READS] [--output OUTPUT]
```

*Input data*:
- Savont classify directory

*output*:
A tab-separated file containing a table that provides an overview of the richness of that dataset. This analysis calculates the number of classifications with a relative abundance higher than the specified values using the parameters.
The following table will be used as an example.
The first row contains a metric called `rel > 0`. This means that it counts all lineages with a relative abundance > 0%.
The second row counts all lineages with a relative abundance greater than `0.1%`, and so forth.

It also calculates the number of "rare species". The user can specify what counts as a "rare species" by setting the maximum relative abundance a rare species can have and the minimum number of reads it should have.
In this case the maximum relative abundance was set to 1%, the minimum number of reads was set to 10 or higher.
The exponential Shannon and inverse Simpson metrics are also calculated.

|   | metrics                           | abundance          |
|---|-----------------------------------|--------------------|
| 0 | rel > 0                           | 361.0              |
| 1 | rel > 0.1                         | 158.0              |
| 2 | rel > 1                           | 18.0               |
| 3 | rel > 5                           | 0.0                |
| 4 | rare_species rel < 1, reads >= 10 | 343.0              |
| 5 | exp_shannon                       | 124.00179832269757 |
| 6 | inverse_simpson                   | 59.6817374328148   |

*Command line arguments*:
##### Mandatory
- `--input_dir`: Savont classify directory

##### Optional
- `--output_dir`: Name and directory of the tsv file written as output. (Default = `./richness.tsv`)
- `--thresholds`: A list of thresholds used to set the rel > [threshold]. (Default = `[0, 0.1, 1, 5]`)
- `--max_abundance`: The maximum relative abundance a species can have to be considered "rare". (Default = `1`)
- `--min_reads`: The minimum number of reads required for a species to be considered "rare".  (Default = `10`)

#### loss_overview
This submodule was created to get a better insight into the information loss that occurs when shorter amplicons are used instead of longer amplicons. This module can also be used to compare different results. It generates plots that give insight into the shared and individual lineages between two different samples.

*Preview commandline*:
```bash
savont-analyse loss_overview [-h] --classify_directories CLASSIFY_DIRECTORIES [CLASSIFY_DIRECTORIES ...] [--names NAMES [NAMES ...]] [--output OUTPUT]
```

*Input data*:
- A list of 2 Savont classify directories

*output*:
This submodule has 2 different types of outputs. It prints a metric called the `Abundance weighted overlap`. But also generates several plots.
It calculates this metric and generates these plots for the following taxonomic ranks: `[lineage, species, genus]`.

The `Abundance weighted overlap` is calculated using the following function:


$$
O = \sum_{i=1}^{n} \min(p_i, q_i)
$$
Where:
- $0$ = Abundance weighted overlap
- $p_i$ = Relative abundance of `[lineage, species, genus]` $i$ (respectively), in sample 1
- $q_i$ = Relative abundance of `[lineage, species, genus]` $i$ (respectively), in sample 2
- $n$ = Total number of unique `[lineage, species, genus]` (respectively) across both samples

The abundances absent from one dataset are treated as **0**

The results range from 0-100 where 0 means there is no abundance overlap, and 100 means the abundance distributions are identical.

The output directory structure for the plots looks like this:
```bash
<outdir>/
  genus/
    venn.svg
    cumulative_indiv_abundances.svg
    cumulative_shared_abundances.svg
    unique_indiv_genus_abundances.svg
    unique_shared_genus_abundances.svg
  lineage/
    venn.svg
    cumulative_indiv_abundances.svg
    cumulative_shared_abundances.svg
    unique_indiv_genus_abundances.svg
    unique_shared_genus_abundances.svg
  species/
    venn.svg
    cumulative_indiv_abundances.svg
    cumulative_shared_abundances.svg
    unique_indiv_genus_abundances.svg
    unique_shared_genus_abundances.svg
```

##### Plots
The following section describes the 5 different plots generated by the submodule

![Venn diagram](docs/outputs/loss_overview/genus/venn.svg)

This figure is the Venn diagram. It highlights the number of shared and individually classified taxonomic ranks for `[lineage, species, genus]` respectively.
This Venn diagram shows that the short-amplicon data found 118 genera that were not found in the long-amplicon set. They do share 149 genera.

The other plots give insight into these found genera. Starting with the shared genera
![cumulative shared](docs/outputs/loss_overview/genus/cumulative_shared_abundances.svg)

This plot shows the cumulative relative abundance for all genera found in both datasets.

![unique shared abundances](docs/outputs/loss_overview/genus/unique_shared_genus_abundances.svg)

This plot shows the relative abundance (on a log scale) for all shared genera in the 2 datasets, sorted descending.

The other 2 plots highlight the individual genera found in dataset 1, and dataset 2 respectively.
![cumulative indiv](docs/outputs/loss_overview/genus/cumulative_indiv_abundances.svg)

This is the same cumulative relative abundance plot as before, but now visualizing the individually found genera.

![unique shared abundances](docs/outputs/loss_overview/genus/unique_indiv_genus_abundances.svg)

This plot shows the relative abundance (in log) for the individually found genera. Sorted descending.

*Command line arguments*:
##### Mandatory
- `--classify_directories`: A list of **2** Savont classify directories (to be compared)

##### Optional
- `--names`: list of 2 names to use in the venn diagram. (Default = `["A", "B"]`)
- `--output`: Directory to write plots to. (Default = `./`)

### Database submodules
The following section will contain an overview of the submodules that are used to create, modify, or change reference databases.

#### customdb
This submodule is used to generate a custom db for wf-16s (the workflow supposed to be replaced by the Savont pipeline).
This was used to create a custom database that contained the same reference sequences as a Savont database, to compare these equally.

Preview commandline*:
```bash
savont-analyse customdb [-h] --db_type {silva,greengenes2} --input_fasta INPUT_FASTA [--tax_file TAX_FILE] [--output_dir OUTPUT_DIR] --db_path DB_PATH
```

*Input data*:
- Input fasta file: Fasta file, from the reference database
- tax file: This is a tax file belonging to the Silva database, used to get a better taxonomic assignment in the db. (`tax_slv_ssu_138.2.txt`)

*output*:
The output consists of 4 different files (5, including the sqlite3 file that gets generated).
- `gg2_renamed.fa`: The new fasta reference file, that has the right format to be used in WF-16s
- `names.dmp`: This file connects every scientific name to a taxID (generated and stored in the sqlite3 db)
- `nodes.dmp`: Holds the taxonomic rank for every taxID
- `ref2taxid.tsv`: Holds the accession from the reference database and connects it to the right taxID.
- `sqlite3.db` A sqlite3 database with 4 columns: `taxid`, `parent_taxid`, `name`, `rank`.

*Command line arguments*:
##### Mandatory
- `--input_fasta`: Path to a fasta file from the reference database.
- `--db_type`: Specifies the format of the database. `{silva, greengenes2}`
- `--db_path`: Path to where the sqlite3 database should be stored. 

##### Optional
- `--tax_file`: Path to the taxonomic help file, that Silva gives. (`tax_slv_ssu_138.2.txt`)
- `--output_dir`: Path to write the output to. (Default = `./`)

#### mergeDB
This submodule can merge 2 reference databases into 1, that can then be used by Savont. (Or to be turned into a custom wf-16s db).
Currently, this module is very limited and is only used to merge PR2 into Silva. Any other databases are currently not supported.

*Preview commandline*:
```bash
savont-analyse customdb [-h] --db_type {silva,greengenes2} --input_fasta INPUT_FASTA [--tax_file TAX_FILE] [--output_dir OUTPUT_DIR] --db_path DB_PATH
```

*Input data*:
- 2 Fasta reference files, one for database 1, the other for database 2
- 2 Support files (for PR2 and Silva:`pr2_version_5.1.1_merged.xlsx` and `taxmap_slv_ssu_ref_nr_138.2.txt`)

*output*:
The output will be 2 files:
- `merged_db.fasta`: The newly merged database
- `taxmap.txt`: A taxmap containing information about all lineages found in the fasta file.


*Command line arguments*:
##### Mandatory
- `--base_db`: Silva fasta file (Savont downloads this).
- `--tax_map`: Silva taxmap file (Savont downloads this).
- `--new_db`: PR2 fasta file.
- `--new_db_merged`: The PR2 merged file (`pr2_version_5.1.1_merged.xlsx`)

##### Optional
- `--output_dir`: Directory where the newly generated DB gets written to. (Default = `./`)

#### PR2Transform
This submodule was used to transform a PR2 database into Silva format, so that it could be used for Savont (as Savont does not **technically** support custom databases).

*Preview commandline*:
```bash
savont-analyse PR2Transform [-h] --pr2_fasta PR2_FASTA --pr2_information PR2_INFORMATION [--output_dir OUTPUT_DIR]
```

*Input data*:
- PR2 reference fasta
- PR2 support information file:`pr2_version_5.1.1_merged.xlsx`, but only these columns: `[pr2_main_id, pr2_accession, genbank_accession, start, end, label, taxo_id]`.

*output*:
The output will be 2 files:
- `merged_db.fasta`: PR2 in Silva format
- `taxmap.txt`: A taxmap containing information about all lineages found in the fasta file.


*Command line arguments*:
##### Mandatory
- `--pr2_fasta`: PR2 fasta file.
- `--pr2_information`: `pr2_version_5.1.1_merged.xlsx`, but only these columns: `[pr2_main_id, pr2_accession, genbank_accession, start, end, label, taxo_id]`.

##### Optional
- `--output_dir`: Directory where the transformed DB gets written to. (Default = `./`)

#### savont_result_merger
This submodule attempts to implement the same tie-breaking algorithm Savont itself uses. This allows one or more Savont results to be merged. These results **MUST** come from the same ASV set.

*Preview commandline*:
```bash
savont-analyse savont_result_merger [-h] --asv_directory ASV_DIRECTORY --classify_directories CLASSIFY_DIRECTORIES [CLASSIFY_DIRECTORIES ...] [--output OUTPUT]
```

*Input data*:
- Savont ASV directory
- Multiple Savont classify directories

*output*:
The output is a merging (using the Savont tie breaking algorithm) of the different input directories

*Command line arguments*:
##### Mandatory
- `--asv_directory`: Savont ASV directory
- `--classify_directories`: A list of 1 or more savont classify directories, that will be merged into one output file.

##### Optional
- `--output`: Directory where the transformed DB gets written to. (Default = `./output.tsv`)

## Author
- [Ramon Reilman](https://github.com/RamonReilman)
