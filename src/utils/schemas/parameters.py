# Note: this schema should be kept in sync with the parameters in constants.py, with the exception that not all of the parameters in DEFAULT_USER_PARAMETERS need to be present, as some are not directly set by the user.

mpcgwas_shared_parameters_properties = {
    "NUM_SNPS": {"type": "integer", "minimum": 1, "maximum": 1_000_000_000},
    "NUM_COVS": {"type": "integer", "minimum": 1, "maximum": 1000},
    "NUM_DIM_TO_REMOVE": {"type": "integer", "minimum": 1, "maximum": 100},
    "SKIP_QC": {"type": "integer", "minimum": 0, "maximum": 1},
    "IMISS_UB": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "HET_LB": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "HET_UB": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "GMISS_UB": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "MAF_LB": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "MAF_UB": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "HWE_UB": {"type": "number", "minimum": 0.0, "maximum": 100.0},
    "LD_DIST_THRES": {"type": "integer", "minimum": 1, "maximum": 1_000_000_000},
}
mpcgwas_advanced_parameters_properties = {
    "ITER_PER_EVAL": {"type": "integer", "minimum": 1, "maximum": 100},
    "NUM_OVERSAMPLE": {"type": "integer", "minimum": 0, "maximum": 100},
    "NUM_POWER_ITER": {"type": "integer", "minimum": 0, "maximum": 100},
    "NBIT_K": {"type": "integer", "minimum": 1, "maximum": 1000},
    "NBIT_F": {"type": "integer", "minimum": 1, "maximum": 1000},
    "NBIT_V": {"type": "integer", "minimum": 1, "maximum": 1000},
    "BASE_P": {"type": "string", "pattern": "^[0-9]{1,999}$"},
}

pca_shared_parameters_properties = {
    "num_columns": {"type": "integer", "minimum": 1, "maximum": 1_000_000_000},
    "num_pcs_to_remove": {"type": "integer", "minimum": 0, "maximum": 100},
}
pca_advanced_parameters_properties = {
    "iter_per_eigenval": {"type": "integer", "minimum": 0, "maximum": 100},
    "num_oversampling": {"type": "integer", "minimum": 0, "maximum": 100},
    "num_power_iters": {"type": "integer", "minimum": 0, "maximum": 100},
    "mpc_field_size": {"type": "integer", "minimum": 1, "maximum": 1000},
    "mpc_data_bits": {"type": "integer", "minimum": 1, "maximum": 1000},
    "mpc_frac_bits": {"type": "integer", "minimum": 1, "maximum": 1000},
}

sfgwas_shared_parameters_properties = {
    "num_snps": {"type": "integer", "minimum": 1, "maximum": 1_000_000_000},
    "num_covs": {"type": "integer", "minimum": 1, "maximum": 1000},
    "num_pcs_to_remove": {"type": "integer", "minimum": 0, "maximum": 100},
    "skip_qc": {"type": "string", "enum": ["false", "true"]},
    "use_cached_qc": {"type": "string", "enum": ["false", "true"]},
    "use_cached_pca": {"type": "string", "enum": ["false", "true"]},
    "use_cached_power_iter": {"type": "string", "enum": ["false", "true"]},
    "imiss_ub": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "het_lb": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "het_ub": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "gmiss": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "maf_lb": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    "hwe_ub": {"type": "number", "minimum": 0.0, "maximum": 100.0},
    "snp_dist_thres": {"type": "integer", "minimum": 0, "maximum": 1_000_000_000},
}
sfgwas_advanced_parameters_properties = {
    "iter_per_eigenval": {"type": "integer", "minimum": 0, "maximum": 100},
    "num_oversampling": {"type": "integer", "minimum": 0, "maximum": 100},
    "num_power_iters": {"type": "integer", "minimum": 0, "maximum": 100},
    "mpc_field_size": {"type": "integer", "minimum": 1, "maximum": 1000},
    "mpc_data_bits": {"type": "integer", "minimum": 1, "maximum": 1000},
    "mpc_frac_bits": {"type": "integer", "minimum": 1, "maximum": 1000},
}

# SF-GWAS-TRACTOR takes the SF-GWAS parameters plus these
sfgwas_tractor_shared_parameters_properties = {
    "tractor_count_threshold": {"type": "integer", "minimum": 0, "maximum": 1_000_000_000},
    "tractor_det_tol": {"type": "number", "minimum": 0.0},
    # two different names of letters, digits or underscores, e.g. AMR,EUR, optionally space-padded
    "tractor_ancestry_labels": {
        "type": "string",
        "pattern": "^\\s*[A-Za-z0-9_]+\\s*,\\s*[A-Za-z0-9_]+\\s*$",
        "not": {"pattern": "^\\s*([A-Za-z0-9_]+)\\s*,\\s*\\1\\s*$"},  # the same name twice
    },
}

sfgwas_lmm_shared_parameters_properties = {
    "num_snps": {"type": "integer", "minimum": 1, "maximum": 1_000_000_000},
    "num_covs": {"type": "integer", "minimum": 1, "maximum": 1000},
    "geno_num_blocks": {"type": "integer", "minimum": 1, "maximum": 100},
    "geno_num_folds": {"type": "integer", "minimum": 1, "maximum": 100},
    "step_2_num_snps": {"type": "integer", "minimum": 1, "maximum": 1_000_000_000},
    "step_2_geno_num_blocks": {"type": "integer", "minimum": 1, "maximum": 100},
}

sfgwas_lmm_advanced_parameters_properties = {
    "mpc_objs_per_block": {"type": "integer", "minimum": 1, "maximum": 100},
    "mpc_num_main_threads": {"type": "integer", "minimum": 1, "maximum": 100},
    "mpc_field_size": {"type": "integer", "minimum": 1, "maximum": 1000},
    "mpc_data_bits": {"type": "integer", "minimum": 1, "maximum": 1000},
    "mpc_frac_bits": {"type": "integer", "minimum": 1, "maximum": 1000},
    "calc_g_capacity": {"type": "integer", "minimum": 1, "maximum": 100},
    "ckks_params": {"type": "string", "pattern": "^PN[0-9]+QP[0-9]+$"},
}

# sfrelate_shared_parameters_properties = {}
sfrelate_advanced_parameters_properties = {
    "PARA": {"type": "number", "minimum": 1, "maximum": 100},
    "ENCLEN": {"type": "integer", "minimum": 1, "maximum": 1000},
    "SEGLEN": {"type": "number", "minimum": 0.0, "maximum": 100.0},
    "STEPLEN": {"type": "number", "minimum": 0.0, "maximum": 100.0},
    "K": {"type": "integer", "minimum": 1, "maximum": 1000},
    "L": {"type": "integer", "minimum": 1, "maximum": 1000},
    "MAXL": {"type": "integer", "minimum": 1, "maximum": 1000},
    "s": {"type": "number", "minimum": 0.0, "maximum": 1.0},
}

secure_dti_shared_parameters_properties = {
    "FEATURE_RANK": {"type": "integer", "minimum": 1, "maximum": 1_000_000_000},
}

secure_dti_advanced_parameters_properties = {
    "NBIT_K": {"type": "integer", "minimum": 1, "maximum": 1000},
    "NBIT_F": {"type": "integer", "minimum": 1, "maximum": 1000},
    "NBIT_V": {"type": "integer", "minimum": 1, "maximum": 1000},
    "BASE_P": {"type": "string", "pattern": "^[0-9]{1,999}$"},
}

# a minor allele frequency above 0 and at most 0.5, in decimal notation (below 0.1, from 0.1, or 0.5)
maf_pattern = "0?\\.(0[0-9]*[1-9][0-9]*|[1-4][0-9]*|50*)"

sfskat_shared_parameters_properties = {
    "chromosomes": {"type": "string", "pattern": "^([Aa][Ll][Ll]|[0-9]{1,2}(,[0-9]{1,2}){0,21})$"},
    "ancestries": {"type": "string", "pattern": "^[A-Za-z]+(,[A-Za-z]+)*$"},
    "global_max_maf": {"type": "string", "pattern": f"^{maf_pattern}(,{maf_pattern})*$"},
    "phenotype_columns": {"type": "string", "pattern": "^[\\w.]+(,[\\w.]+)*$"},
    "covariate_columns": {"type": "string", "pattern": "^[\\w.]+(,[\\w.]+)*$"},
    # no longer used, but still sent by studies created before covariate_columns replaced num_cov,
    # before each participant had their own MASKS, or before secure-skat replaced max_maf with
    # global_max_maf and the prepare-only local_max_maf
    "num_cov": {"type": "integer", "minimum": 0, "maximum": 1000},
    "masks": {"type": "string", "pattern": "^[\\w.]+=[\\w.]+(,[\\w.]+=[\\w.]+)*$"},
    "max_maf": {"type": "number", "minimum": 0.0, "maximum": 1.0},
}

sfskat_advanced_parameters_properties = {
    "ckks": {"type": "string", "pattern": "^PN[0-9]+QP[0-9]+S[0-9]+$"},
    "mpc_num_threads": {"type": "integer", "minimum": 1, "maximum": 128},
    "data_bits": {"type": "integer", "minimum": 1, "maximum": 1000},
    "fractional_bits": {"type": "integer", "minimum": 1, "maximum": 1000},
    "probes": {"type": "integer", "minimum": 1, "maximum": 1000},
    # no longer used, but still sent by studies created before secure-skat dropped it
    "seed": {"type": "integer", "minimum": 0, "maximum": 1_000_000_000},
}

default_user_parameters_properties = {
    # "PUBLIC_KEY":
    "GCP_PROJECT": {
        "type": "string",
        "pattern": "^$|^[a-z]([a-z0-9-]{4,28}[a-z0-9])?$",
    },
    "DATA_PATH": {
        "type": "string",
        "pattern": "^$|^([a-zA-Z0-9_.-]+/)*([a-zA-Z0-9_.-]+)$",
        "maxLength": 1000,
    },
    # "GENO_BINARY_FILE_PREFIX":
    # NUM_INDS<UUID> (see patternProperties below)
    # "NUM_THREADS":
    "NUM_CPUS": {"type": "integer", "minimum": 1, "maximum": 1_000},
    # "ZONE":
    "BOOT_DISK_SIZE": {"type": "integer", "minimum": 10, "maximum": 10_000},
    # "DATA_HASH":
    # "IP_ADDRESS":
    # "PORTS":
    # "AUTH_KEY":
    # SF-SKAT only; MASKS is no longer used, but still sent for studies created before it was dropped
    "MASKS": {"type": "string", "pattern": "^[\\w.]+=[\\w.]+(,[\\w.]+=[\\w.]+)*$"},
    "PRINT_LOGS": {"type": "string", "enum": ["false", "true"]},
    "SEND_RESULTS": {"type": "string", "enum": ["Yes", "No"]},
    "RESULTS_PATH": {"type": "string", "pattern": "^$|^[a-z0-9][a-z0-9._-]{2,62}/.+$"},
    "CREATE_VM": {"type": "string", "enum": ["Yes", "No"]},
    "DELETE_VM": {"type": "string", "enum": ["Yes", "No"]},
}

parameters_schema = {
    "type": "object",
    "properties": {
        **mpcgwas_shared_parameters_properties,
        **mpcgwas_advanced_parameters_properties,
        **pca_shared_parameters_properties,
        **pca_advanced_parameters_properties,
        **sfgwas_shared_parameters_properties,
        **sfgwas_advanced_parameters_properties,
        **sfgwas_tractor_shared_parameters_properties,
        **sfgwas_lmm_shared_parameters_properties,
        **sfgwas_lmm_advanced_parameters_properties,
        # **sfrelate_shared_parameters_properties,
        **sfrelate_advanced_parameters_properties,
        **secure_dti_shared_parameters_properties,
        **secure_dti_advanced_parameters_properties,
        **sfskat_shared_parameters_properties,
        **sfskat_advanced_parameters_properties,
        **default_user_parameters_properties,
    },
    "patternProperties": {
        "^NUM_INDS[\\w-]{,64}$": {
            "anyOf": [
                {"type": "integer", "minimum": 1, "maximum": 1_000_000_000},
                # SF-SKAT no longer asks for it, but earlier versions counted it per ancestry, e.g. "EUR=1000,AFR=500"
                {"type": "string", "pattern": "^[A-Za-z]+=[1-9][0-9]{0,8}(,[A-Za-z]+=[1-9][0-9]{0,8})*$"},
            ]
        }
    },
    "additionalProperties": False,
}
